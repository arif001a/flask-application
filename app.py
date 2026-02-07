from flask import Flask, render_template, redirect, url_for, flash, request
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from datetime import datetime, date
from config import Config
from models import db, User, Appointment
from forms import RegistrationForm, LoginForm, BookAppointmentForm, AdminApprovalForm

def create_app():
    """Application factory function"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize extensions
    db.init_app(app)
    login_manager = LoginManager()
    login_manager.init_app(app)
    login_manager.login_view = 'login'
    login_manager.login_message = 'Please log in to access this page.'
    login_manager.login_message_category = 'info'
    
    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    # Create database tables
    with app.app_context():
        db.create_all()
    
    # ==================== Authentication Routes ====================
    
    @app.route('/')
    def index():
        """Home page"""
        if current_user.is_authenticated:
            if current_user.is_admin:
                return redirect(url_for('admin_dashboard'))
            return redirect(url_for('dashboard'))
        return redirect(url_for('login'))
    
    @app.route('/register', methods=['GET', 'POST'])
    def register():
        """Registration page for clients"""
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        
        form = RegistrationForm()
        if form.validate_on_submit():
            user = User(
                username=form.username.data,
                email=form.email.data,
                full_name=form.full_name.data,
                phone=form.phone.data
            )
            user.set_password(form.password.data)
            
            db.session.add(user)
            db.session.commit()
            
            flash('Account created successfully! You can now log in.', 'success')
            return redirect(url_for('login'))
        
        return render_template('register.html', form=form, shop_name='Arif Mechanics')
    
    @app.route('/login', methods=['GET', 'POST'])
    def login():
        """Login page"""
        if current_user.is_authenticated:
            return redirect(url_for('dashboard'))
        
        form = LoginForm()
        if form.validate_on_submit():
            user = User.query.filter_by(username=form.username.data).first()
            
            if user is None or not user.check_password(form.password.data):
                flash('Invalid username or password', 'danger')
                return redirect(url_for('login'))
            
            login_user(user, remember=form.remember_me.data)
            
            next_page = request.args.get('next')
            if user.is_admin:
                return redirect(next_page or url_for('admin_dashboard'))
            else:
                return redirect(next_page or url_for('dashboard'))
        
        return render_template('login.html', form=form, shop_name='Arif Mechanics')
    
    @app.route('/logout')
    @login_required
    def logout():
        """Logout user"""
        logout_user()
        flash('You have been logged out.', 'info')
        return redirect(url_for('login'))
    
    # ==================== Client Routes ====================
    
    @app.route('/dashboard')
    @login_required
    def dashboard():
        """Client dashboard"""
        if current_user.is_admin:
            return redirect(url_for('admin_dashboard'))
        
        appointments = Appointment.query.filter_by(client_id=current_user.id).order_by(
            Appointment.created_at.desc()
        ).all()
        
        return render_template(
            'client_dashboard.html',
            appointments=appointments,
            shop_name='Arif Mechanics'
        )
    
    @app.route('/book-appointment', methods=['GET', 'POST'])
    @login_required
    def book_appointment():
        """Book an appointment"""
        if current_user.is_admin:
            return redirect(url_for('admin_dashboard'))
        
        form = BookAppointmentForm()
        if form.validate_on_submit():
            # Validate time format
            try:
                time_obj = datetime.strptime(form.preferred_time.data, '%H:%M').time()
            except ValueError:
                flash('Invalid time format. Please use HH:MM format.', 'danger')
                return redirect(url_for('book_appointment'))
            
            # Validate date is not in the past
            if form.preferred_date.data < date.today():
                flash('Please select a future date.', 'danger')
                return redirect(url_for('book_appointment'))
            
            appointment = Appointment(
                client_id=current_user.id,
                tv_model=form.tv_model.data,
                problem_description=form.problem_description.data,
                preferred_date=form.preferred_date.data,
                preferred_time=form.preferred_time.data
            )
            
            db.session.add(appointment)
            db.session.commit()
            
            flash('Appointment request submitted successfully! The admin will review and contact you soon.', 'success')
            return redirect(url_for('dashboard'))
        
        return render_template('book_appointment.html', form=form, shop_name='Arif Mechanics')
    
    @app.route('/appointment/<int:appointment_id>')
    @login_required
    def view_appointment(appointment_id):
        """View appointment details"""
        appointment = Appointment.query.get_or_404(appointment_id)
        
        # Check if user is the client or admin
        if appointment.client_id != current_user.id and not current_user.is_admin:
            flash('Unauthorized access', 'danger')
            return redirect(url_for('dashboard'))
        
        return render_template('appointment_detail.html', appointment=appointment, shop_name='Arif Mechanics')
    
    # ==================== Admin Routes ====================
    
    @app.route('/admin/dashboard')
    @login_required
    def admin_dashboard():
        """Admin dashboard"""
        if not current_user.is_admin:
            flash('Admin access required', 'danger')
            return redirect(url_for('dashboard'))
        
        # Get all appointments grouped by status
        pending = Appointment.query.filter_by(status='pending').order_by(
            Appointment.created_at.desc()
        ).all()
        
        accepted = Appointment.query.filter_by(status='accepted').order_by(
            Appointment.created_at.desc()
        ).all()
        
        rejected = Appointment.query.filter_by(status='rejected').order_by(
            Appointment.created_at.desc()
        ).all()
        
        completed = Appointment.query.filter_by(status='completed').order_by(
            Appointment.created_at.desc()
        ).all()
        
        return render_template(
            'admin_dashboard.html',
            pending=pending,
            accepted=accepted,
            rejected=rejected,
            completed=completed,
            shop_name='Arif Mechanics'
        )
    
    @app.route('/admin/appointment/<int:appointment_id>/accept', methods=['POST'])
    @login_required
    def accept_appointment(appointment_id):
        """Accept an appointment"""
        if not current_user.is_admin:
            flash('Admin access required', 'danger')
            return redirect(url_for('dashboard'))
        
        appointment = Appointment.query.get_or_404(appointment_id)
        appointment.status = 'accepted'
        appointment.updated_at = datetime.utcnow()
        db.session.commit()
        
        flash(f'Appointment #{appointment_id} accepted!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    @app.route('/admin/appointment/<int:appointment_id>/reject', methods=['POST'])
    @login_required
    def reject_appointment(appointment_id):
        """Reject an appointment"""
        if not current_user.is_admin:
            flash('Admin access required', 'danger')
            return redirect(url_for('dashboard'))
        
        form = AdminApprovalForm()
        if form.validate_on_submit():
            appointment = Appointment.query.get_or_404(appointment_id)
            appointment.status = 'rejected'
            appointment.admin_notes = form.admin_notes.data
            appointment.updated_at = datetime.utcnow()
            db.session.commit()
            
            flash(f'Appointment #{appointment_id} rejected!', 'success')
            return redirect(url_for('admin_dashboard'))
        
        appointment = Appointment.query.get_or_404(appointment_id)
        return render_template('reject_appointment.html', appointment=appointment, form=form, shop_name='Arif Mechanics')
    
    @app.route('/admin/appointment/<int:appointment_id>/complete', methods=['POST'])
    @login_required
    def complete_appointment(appointment_id):
        """Mark appointment as completed"""
        if not current_user.is_admin:
            flash('Admin access required', 'danger')
            return redirect(url_for('dashboard'))
        
        appointment = Appointment.query.get_or_404(appointment_id)
        appointment.status = 'completed'
        appointment.updated_at = datetime.utcnow()
        db.session.commit()
        
        flash(f'Appointment #{appointment_id} marked as completed!', 'success')
        return redirect(url_for('admin_dashboard'))
    
    # ==================== Error Handlers ====================
    
    @app.errorhandler(404)
    def not_found(error):
        return render_template('404.html', shop_name='Arif Mechanics'), 404
    
    @app.errorhandler(500)
    def server_error(error):
        return render_template('500.html', shop_name='Arif Mechanics'), 500
    
    return app


if __name__ == '__main__':
    app = create_app()
    app.run(debug=True)
