"""
Create Admin User Script
Run this script to create an admin account for managing appointments
Usage: python create_admin.py
"""

import os
import sys
from app import create_app
from models import db, User

def create_admin():
    """Create an admin user"""
    app = create_app()
    
    with app.app_context():
        # Check if admin already exists
        admin = User.query.filter_by(username='admin').first()
        if admin:
            print("❌ Admin user already exists!")
            return
        
        print("=" * 50)
        print("Create Admin Account")
        print("=" * 50)
        
        # Get admin details
        username = input("Enter admin username (default: admin): ").strip() or 'admin'
        email = input("Enter admin email: ").strip()
        full_name = input("Enter admin full name: ").strip()
        phone = input("Enter admin phone number: ").strip()
        password = input("Enter admin password: ").strip()
        password_confirm = input("Confirm admin password: ").strip()
        
        # Validate inputs
        if not email or not full_name or not password:
            print("❌ Username, email, full name, and password are required!")
            return
        
        if password != password_confirm:
            print("❌ Passwords do not match!")
            return
        
        if len(password) < 6:
            print("❌ Password must be at least 6 characters!")
            return
        
        # Check if username already exists
        if User.query.filter_by(username=username).first():
            print(f"❌ Username '{username}' already exists!")
            return
        
        if User.query.filter_by(email=email).first():
            print(f"❌ Email '{email}' already registered!")
            return
        
        # Create admin user
        try:
            admin = User(
                username=username,
                email=email,
                full_name=full_name,
                phone=phone,
                is_admin=True
            )
            admin.set_password(password)
            
            db.session.add(admin)
            db.session.commit()
            
            print("\n" + "=" * 50)
            print("✅ Admin account created successfully!")
            print("=" * 50)
            print(f"Username: {username}")
            print(f"Email: {email}")
            print("=" * 50)
            print("You can now login with these credentials.")
            
        except Exception as e:
            db.session.rollback()
            print(f"❌ Error creating admin: {str(e)}")

if __name__ == '__main__':
    create_admin()
