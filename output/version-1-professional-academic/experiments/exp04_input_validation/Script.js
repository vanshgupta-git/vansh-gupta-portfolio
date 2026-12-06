// Experiment 04: Form Input Validation Script
// Raj Kumar Goel Institute of Technology, Ghaziabad

document.addEventListener('DOMContentLoaded', function() {
    var form = document.getElementById('registrationForm');
    if (!form) return;

    form.addEventListener('submit', function(event) {
        var valid = true;

        // Clear previous errors
        var errorElements = document.querySelectorAll('.error');
        errorElements.forEach(function(error) {
            error.style.display = 'none';
        });

        // Validate Username
        var username = document.getElementById('username').value;
        if (username.trim() === '') {
            document.getElementById('usernameError').style.display = 'block';
            valid = false;
        }

        // Validate Email
        var email = document.getElementById('email').value;
        var emailPattern = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
        if (!emailPattern.test(email)) {
            document.getElementById('emailError').style.display = 'block';
            valid = false;
        }

        // Validate Phone Number
        var phone = document.getElementById('phone').value;
        var phonePattern = /^\d{10}$/; // Adjust regex based on your requirement
        if (!phonePattern.test(phone)) {
            document.getElementById('phoneError').style.display = 'block';
            valid = false;
        }

        // Validate Password
        var password = document.getElementById('password').value;
        if (password === '') {
            document.getElementById('passwordError').style.display = 'block';
            valid = false;
        }

        if (!valid) {
            event.preventDefault(); // Prevent form submission
        }
    });
});
