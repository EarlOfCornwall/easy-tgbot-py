// Additional JavaScript for easy-tgbot documentation

// Initialize tooltips
document.addEventListener('DOMContentLoaded', function() {
  // Add copy button to code blocks
  const codeBlocks = document.querySelectorAll('pre code');
  codeBlocks.forEach(block => {
    const button = document.createElement('button');
    button.className = 'md-code-copy-button';
    button.textContent = '📋';
    button.title = 'Copy code';
    
    button.addEventListener('click', function() {
      navigator.clipboard.writeText(block.textContent).then(() => {
        button.textContent = '✅';
        setTimeout(() => {
          button.textContent = '📋';
        }, 2000);
      });
    });
    
    const pre = block.parentElement;
    pre.style.position = 'relative';
    pre.appendChild(button);
  });
  
  // Add smooth scrolling for navigation
  document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
      e.preventDefault();
      const target = document.querySelector(this.getAttribute('href'));
      if (target) {
        target.scrollIntoView({
          behavior: 'smooth',
          block: 'start'
        });
      }
    });
  });
  
  // Add keyboard shortcuts
  document.addEventListener('keydown', function(e) {
    // Ctrl/Cmd + K to focus search
    if ((e.ctrlKey || e.metaKey) && e.key === 'k') {
      e.preventDefault();
      const searchInput = document.querySelector('.md-search__input');
      if (searchInput) {
        searchInput.focus();
      }
    }
    
    // Escape to close search
    if (e.key === 'Escape') {
      const searchInput = document.querySelector('.md-search__input');
      if (searchInput && document.activeElement === searchInput) {
        searchInput.blur();
      }
    }
  });
  
  // Add active class to current navigation item
  const sections = document.querySelectorAll('section[id]');
  const navLinks = document.querySelectorAll('.md-nav__link');
  
  window.addEventListener('scroll', () => {
    let current = '';
    sections.forEach(section => {
      const sectionTop = section.offsetTop;
      const sectionHeight = section.clientHeight;
      if (scrollY >= sectionTop - 100) {
        current = section.getAttribute('id');
      }
    });
    
    navLinks.forEach(link => {
      link.classList.remove('md-nav__link--active');
      if (link.getAttribute('href') === `#${current}`) {
        link.classList.add('md-nav__link--active');
      }
    });
  });
  
  // Add expand/collapse functionality for details elements
  const detailsElements = document.querySelectorAll('details');
  detailsElements.forEach(details => {
    const summary = details.querySelector('summary');
    if (summary) {
      summary.style.cursor = 'pointer';
      summary.addEventListener('click', function(e) {
        e.preventDefault();
        details.open = !details.open;
      });
    }
  });
  
  // Add syntax highlighting for code blocks
  const codeElements = document.querySelectorAll('pre code');
  codeElements.forEach(code => {
    // Add language class if not present
    if (!code.classList.contains('language-python') && 
        !code.classList.contains('language-bash') &&
        !code.classList.contains('language-yaml') &&
        !code.classList.contains('language-toml') &&
        !code.classList.contains('language-javascript')) {
      code.classList.add('language-python');
    }
  });
});

// Add theme toggle functionality
function toggleTheme() {
  const html = document.documentElement;
  const currentTheme = html.getAttribute('data-md-theme');
  const newTheme = currentTheme === 'default' ? 'slate' : 'default';
  
  html.setAttribute('data-md-theme', newTheme);
  localStorage.setItem('theme', newTheme);
}

// Load saved theme
document.addEventListener('DOMContentLoaded', function() {
  const savedTheme = localStorage.getItem('theme');
  if (savedTheme) {
    document.documentElement.setAttribute('data-md-theme', savedTheme);
  }
});

// Add search functionality enhancements
function enhanceSearch() {
  const searchInput = document.querySelector('.md-search__input');
  if (searchInput) {
    let searchTimeout;
    
    searchInput.addEventListener('input', function() {
      clearTimeout(searchTimeout);
      searchTimeout = setTimeout(() => {
        const query = this.value.toLowerCase();
        const results = document.querySelectorAll('.md-search-result');
        
        results.forEach(result => {
          const text = result.textContent.toLowerCase();
          if (text.includes(query)) {
            result.style.display = 'block';
          } else {
            result.style.display = 'none';
          }
        });
      }, 300);
    });
  }
}

// Initialize search enhancements
document.addEventListener('DOMContentLoaded', enhanceSearch);

// Add print functionality
function printPage() {
  window.print();
}

// Add keyboard shortcut for print
document.addEventListener('keydown', function(e) {
  if ((e.ctrlKey || e.metaKey) && e.key === 'p') {
    e.preventDefault();
    printPage();
  }
});

// Add analytics tracking (if enabled)
function trackEvent(eventName, eventData = {}) {
  if (typeof gtag !== 'undefined') {
    gtag('event', eventName, eventData);
  }
}

// Track page view
document.addEventListener('DOMContentLoaded', function() {
  trackEvent('page_view', {
    page_title: document.title,
    page_location: window.location.href
  });
});

// Track outbound link clicks
document.addEventListener('click', function(e) {
  const link = e.target.closest('a');
  if (link && link.hostname !== window.location.hostname) {
    trackEvent('outbound_link', {
      link_text: link.textContent,
      link_url: link.href
    });
  }
});

// Add loading indicator for async operations
function showLoading(element) {
  const originalContent = element.innerHTML;
  element.innerHTML = '<div class="loading">Loading...</div>';
  element.disabled = true;
  
  return function() {
    element.innerHTML = originalContent;
    element.disabled = false;
  };
}

// Add error handling for async operations
function handleError(error, element) {
  const errorMessage = document.createElement('div');
  errorMessage.className = 'error';
  errorMessage.textContent = `Error: ${error.message}`;
  element.parentNode.insertBefore(errorMessage, element.nextSibling);
}

// Utility functions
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

function throttle(func, limit) {
  let inThrottle;
  return function() {
    const args = arguments;
    const context = this;
    if (!inThrottle) {
      func.apply(context, args);
      inThrottle = true;
      setTimeout(() => inThrottle = false, limit);
    }
  };
}