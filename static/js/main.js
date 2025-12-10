// Main JavaScript file for the Ad Fraud Detection application

// Document ready function
$(document).ready(function() {
    console.log("Ad Fraud Detection application loaded");
    
    // Add any global event handlers here
    
    // Smooth scrolling for anchor links
    $('a[href^="#"]').on('click', function(event) {
        var target = $(this.getAttribute('href'));
        if (target.length) {
            event.preventDefault();
            $('html, body').stop().animate({
                scrollTop: target.offset().top
            }, 1000);
        }
    });
    
    // Form submission handling
    $('form').on('submit', function() {
        // Add loading indicators or disable buttons during submission
        $(this).find('button[type="submit"]').prop('disabled', true);
    });
});

// Function to show notification alerts
function showAlert(message, type = 'info') {
    const alertHtml = `
        <div class="alert alert-${type} alert-dismissible fade show" role="alert">
            ${message}
            <button type="button" class="btn-close" data-bs-dismiss="alert" aria-label="Close"></button>
        </div>
    `;
    
    $('#notification-container').html(alertHtml);
    
    // Auto dismiss after 5 seconds
    setTimeout(function() {
        $('.alert').alert('close');
    }, 5000);
}

// Function to format numbers with commas
function formatNumber(num) {
    return num.toString().replace(/\B(?=(\d{3})+(?!\d))/g, ",");
}

// Function to validate file uploads
function validateFileUpload(input) {
    const fileName = input.value;
    const fileExtension = fileName.split('.').pop().toLowerCase();
    
    if (fileExtension !== 'csv' && fileExtension !== 'json') {
        showAlert('Please select a valid CSV or JSON file.', 'danger');
        input.value = '';
        return false;
    }
    
    return true;
}

// Function to toggle loading spinner
function toggleLoading(show) {
    if (show) {
        $('.loading-spinner').removeClass('d-none');
    } else {
        $('.loading-spinner').addClass('d-none');
    }
}