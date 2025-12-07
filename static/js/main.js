/**
 * StackOverflow Clone - Main JavaScript
 */

document.addEventListener('DOMContentLoaded', function() {
    // Initialize all components
    initVoting();
    initComments();
    initSearch();
    initTooltips();
});

/**
 * Initialize voting functionality
 */
function initVoting() {
    const voteBtns = document.querySelectorAll('.vote-btn');
    
    voteBtns.forEach(btn => {
        btn.addEventListener('click', async function(e) {
            e.preventDefault();
            
            if (this.disabled) {
                showToast('Please log in to vote', 'warning');
                return;
            }
            
            const voteType = this.dataset.voteType;
            const questionId = this.dataset.questionId;
            const answerId = this.dataset.answerId;
            
            try {
                const response = await submitVote(voteType, questionId, answerId);
                
                if (response.error) {
                    showToast(response.error, 'danger');
                    return;
                }
                
                // Update UI
                updateVoteUI(this, response);
                
            } catch (error) {
                showToast('Error submitting vote', 'danger');
                console.error(error);
            }
        });
    });
}

/**
 * Submit vote to server
 */
async function submitVote(voteType, questionId, answerId) {
    const formData = new FormData();
    formData.append('vote_type', voteType);
    formData.append('csrfmiddlewaretoken', getCSRFToken());
    
    if (questionId) formData.append('question_id', questionId);
    if (answerId) formData.append('answer_id', answerId);
    
    const response = await fetch('/vote/', {
        method: 'POST',
        body: formData
    });
    
    return await response.json();
}

/**
 * Update vote UI after successful vote
 */
function updateVoteUI(button, response) {
    const container = button.parentElement;
    const countEl = container.querySelector('.vote-count');
    
    // Update count
    countEl.textContent = response.vote_count;
    
    // Update button states
    container.querySelectorAll('.vote-btn').forEach(btn => {
        btn.classList.remove('active');
    });
    
    if (response.user_vote !== 0) {
        button.classList.add('active');
    }
    
    // Add animation
    countEl.style.transform = 'scale(1.2)';
    setTimeout(() => {
        countEl.style.transform = 'scale(1)';
    }, 200);
}

/**
 * Initialize comment functionality
 */
function initComments() {
    // Toggle comment form
    document.querySelectorAll('.add-comment-btn').forEach(btn => {
        btn.addEventListener('click', function() {
            const questionId = this.dataset.questionId;
            const answerId = this.dataset.answerId;
            const formId = questionId ? 
                `comment-form-q-${questionId}` : 
                `comment-form-a-${answerId}`;
            
            const form = document.getElementById(formId);
            if (form) {
                form.style.display = form.style.display === 'none' ? 'block' : 'none';
                
                // Focus textarea
                if (form.style.display === 'block') {
                    form.querySelector('textarea').focus();
                }
            }
        });
    });
    
    // Submit comment
    document.querySelectorAll('.submit-comment').forEach(btn => {
        btn.addEventListener('click', async function() {
            const questionId = this.dataset.questionId;
            const answerId = this.dataset.answerId;
            const formId = questionId ? 
                `comment-form-q-${questionId}` : 
                `comment-form-a-${answerId}`;
            
            const textarea = document.querySelector(`#${formId} textarea`);
            const body = textarea.value.trim();
            
            if (!body) {
                showToast('Comment cannot be empty', 'warning');
                return;
            }
            
            try {
                const response = await submitComment(body, questionId, answerId);
                
                if (response.error) {
                    showToast(response.error, 'danger');
                    return;
                }
                
                // Reload to show new comment
                location.reload();
                
            } catch (error) {
                showToast('Error posting comment', 'danger');
                console.error(error);
            }
        });
    });
}

/**
 * Submit comment to server
 */
async function submitComment(body, questionId, answerId) {
    const formData = new FormData();
    formData.append('body', body);
    formData.append('csrfmiddlewaretoken', getCSRFToken());
    
    if (questionId) formData.append('question_id', questionId);
    if (answerId) formData.append('answer_id', answerId);
    
    const response = await fetch('/comment/', {
        method: 'POST',
        body: formData
    });
    
    return await response.json();
}

/**
 * Initialize search functionality
 */
function initSearch() {
    const searchInput = document.querySelector('.search-form input');
    
    if (searchInput) {
        // Add keyboard shortcut (/)
        document.addEventListener('keydown', function(e) {
            if (e.key === '/' && !isInputFocused()) {
                e.preventDefault();
                searchInput.focus();
            }
        });
        
        // Escape to blur
        searchInput.addEventListener('keydown', function(e) {
            if (e.key === 'Escape') {
                this.blur();
            }
        });
    }
}

/**
 * Initialize Bootstrap tooltips
 */
function initTooltips() {
    const tooltipTriggerList = document.querySelectorAll('[data-bs-toggle="tooltip"]');
    tooltipTriggerList.forEach(el => {
        new bootstrap.Tooltip(el);
    });
}

/**
 * Get CSRF token from cookie
 */
function getCSRFToken() {
    const name = 'csrftoken';
    let cookieValue = null;
    
    if (document.cookie && document.cookie !== '') {
        const cookies = document.cookie.split(';');
        for (let i = 0; i < cookies.length; i++) {
            const cookie = cookies[i].trim();
            if (cookie.substring(0, name.length + 1) === (name + '=')) {
                cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                break;
            }
        }
    }
    
    // Fallback to hidden input if cookie not found
    if (!cookieValue) {
        const csrfInput = document.querySelector('input[name="csrfmiddlewaretoken"]');
        if (csrfInput) {
            cookieValue = csrfInput.value;
        }
    }
    
    return cookieValue;
}

/**
 * Check if an input element is focused
 */
function isInputFocused() {
    const activeElement = document.activeElement;
    return activeElement.tagName === 'INPUT' || 
           activeElement.tagName === 'TEXTAREA' ||
           activeElement.isContentEditable;
}

/**
 * Show toast notification
 */
function showToast(message, type = 'info') {
    // Create toast container if it doesn't exist
    let toastContainer = document.querySelector('.toast-container');
    if (!toastContainer) {
        toastContainer = document.createElement('div');
        toastContainer.className = 'toast-container position-fixed top-0 end-0 p-3';
        toastContainer.style.zIndex = '9999';
        document.body.appendChild(toastContainer);
    }
    
    // Create toast element
    const toastId = 'toast-' + Date.now();
    const toast = document.createElement('div');
    toast.className = `toast align-items-center text-bg-${type} border-0`;
    toast.id = toastId;
    toast.setAttribute('role', 'alert');
    toast.innerHTML = `
        <div class="d-flex">
            <div class="toast-body">${message}</div>
            <button type="button" class="btn-close btn-close-white me-2 m-auto" 
                    data-bs-dismiss="toast"></button>
        </div>
    `;
    
    toastContainer.appendChild(toast);
    
    // Show toast
    const bsToast = new bootstrap.Toast(toast, { delay: 3000 });
    bsToast.show();
    
    // Remove from DOM after hidden
    toast.addEventListener('hidden.bs.toast', function() {
        toast.remove();
    });
}

/**
 * Confirm action with modal
 */
function confirmAction(message, callback) {
    if (confirm(message)) {
        callback();
    }
}

/**
 * Format relative time
 */
function formatRelativeTime(date) {
    const now = new Date();
    const diff = now - new Date(date);
    const seconds = Math.floor(diff / 1000);
    const minutes = Math.floor(seconds / 60);
    const hours = Math.floor(minutes / 60);
    const days = Math.floor(hours / 24);
    
    if (days > 0) return `${days} day${days > 1 ? 's' : ''} ago`;
    if (hours > 0) return `${hours} hour${hours > 1 ? 's' : ''} ago`;
    if (minutes > 0) return `${minutes} minute${minutes > 1 ? 's' : ''} ago`;
    return 'just now';
}

/**
 * Debounce function
 */
function debounce(func, wait) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

// Export for global use
window.showToast = showToast;
window.confirmAction = confirmAction;

