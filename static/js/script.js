// ==================== Close Flash Messages ====================
document.addEventListener('DOMContentLoaded', function() {
    // Auto-close alerts after 5 seconds
    const alerts = document.querySelectorAll('.alert');
    alerts.forEach(alert => {
        setTimeout(() => {
            alert.style.transition = 'opacity 0.5s ease-out';
            alert.style.opacity = '0';
            setTimeout(() => {
                alert.remove();
            }, 500);
        }, 5000);
    });
});

// ==================== Form Validation ====================
function validateAppointmentForm(form) {
    const date = document.querySelector('[name="preferred_date"]').value;
    const time = document.querySelector('[name="preferred_time"]').value;
    
    // Check date format
    const dateRegex = /^\d{4}-\d{2}-\d{2}$/;
    if (!dateRegex.test(date)) {
        alert('Please select a valid date');
        return false;
    }
    
    // Check time format (HH:MM)
    const timeRegex = /^([0-1]?[0-9]|2[0-3]):[0-5][0-9]$/;
    if (!timeRegex.test(time)) {
        alert('Please enter time in HH:MM format (24-hour)');
        return false;
    }
    
    return true;
}

// ==================== Appointment Filtering ====================
function filterAppointments(status) {
    const cards = document.querySelectorAll('.appointment-card');
    let visibleCount = 0;
    
    cards.forEach(card => {
        if (status === 'all' || card.getAttribute('data-status') === status) {
            card.style.display = 'block';
            visibleCount++;
        } else {
            card.style.display = 'none';
        }
    });
    
    // Show "no data" message if no appointments match filter
    if (visibleCount === 0) {
        const noData = document.querySelector('.no-data');
        if (!noData) {
            const container = document.querySelector('.appointments-grid');
            if (container) {
                container.innerHTML = '<p class="no-data">No appointments found for this status.</p>';
            }
        }
    }
}

// ==================== Confirmation Dialogs ====================
function confirmAction(message) {
    return confirm(message);
}

// ==================== Smooth Scrolling ====================
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function(e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({
                behavior: 'smooth'
            });
        }
    });
});

// ==================== Form Input Helpers ====================
function formatPhoneNumber(input) {
    const value = input.value.replace(/\D/g, '');
    const areaCode = value.slice(0, 3);
    const prefix = value.slice(3, 6);
    const lineNumber = value.slice(6, 10);
    
    if (value.length > 6) {
        input.value = `(${areaCode}) ${prefix}-${lineNumber}`;
    } else if (value.length > 3) {
        input.value = `(${areaCode}) ${prefix}`;
    } else if (value.length > 0) {
        input.value = `(${areaCode}`;
    }
}

// ==================== Date & Time Pickers ====================
function initializeDatePicker() {
    const dateInput = document.querySelector('[name="preferred_date"]');
    if (dateInput) {
        // Set minimum date to today
        const today = new Date().toISOString().split('T')[0];
        dateInput.setAttribute('min', today);
    }
}

// Call date picker initialization on page load
document.addEventListener('DOMContentLoaded', initializeDatePicker);

// ==================== Responsive Menu ====================
function toggleMobileMenu() {
    const navMenu = document.querySelector('.nav-menu');
    if (navMenu) {
        navMenu.classList.toggle('active');
    }
}

// ==================== Status Badge Colors ====================
function getStatusColor(status) {
    const colors = {
        'pending': '#f39c12',
        'accepted': '#27ae60',
        'rejected': '#e74c3c',
        'completed': '#3498db'
    };
    return colors[status] || '#95a5a6';
}

// ==================== Table Row Actions ====================
document.addEventListener('DOMContentLoaded', function() {
    const deleteButtons = document.querySelectorAll('[data-confirm]');
    deleteButtons.forEach(button => {
        button.addEventListener('click', function(e) {
            if (!confirm(this.getAttribute('data-confirm'))) {
                e.preventDefault();
            }
        });
    });
});

// ==================== Utility Functions ====================
function showNotification(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type}`;
    alertDiv.innerHTML = `
        <span>${message}</span>
        <button class="close-btn" onclick="this.parentElement.style.display='none';">×</button>
    `;
    
    const container = document.querySelector('.flash-container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
    }
    
    // Auto remove after 5 seconds
    setTimeout(() => {
        alertDiv.style.opacity = '0';
        alertDiv.style.transition = 'opacity 0.5s ease-out';
        setTimeout(() => {
            alertDiv.remove();
        }, 500);
    }, 5000);
}

// ==================== Print Appointment ====================
function printAppointment() {
    window.print();
}

// ==================== Export to CSV (Admin Only) ====================
function exportTableToCSV(tableId, filename = 'appointments.csv') {
    const table = document.getElementById(tableId);
    if (!table) return;
    
    let csv = [];
    const rows = table.querySelectorAll('tr');
    
    rows.forEach(row => {
        const cols = row.querySelectorAll('td, th');
        const rowData = Array.from(cols).map(col => col.textContent.trim()).join(',');
        csv.push(rowData);
    });
    
    const csvContent = 'data:text/csv;charset=utf-8,' + csv.join('\n');
    const link = document.createElement('a');
    link.href = encodeURI(csvContent);
    link.download = filename;
    link.click();
}
