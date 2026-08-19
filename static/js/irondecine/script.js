// Navigation toggle for mobile
const navToggle = document.querySelector('.nav-toggle');
const navLinks = document.querySelector('.nav-links');

navToggle.addEventListener('click', () => {
  navLinks.classList.toggle('open');
  navToggle.classList.toggle('active');
});

// Close mobile nav menu when clicking on a nav link
navLinks.querySelectorAll('a').forEach(link => {
  link.addEventListener('click', () => {
    if (navLinks.classList.contains('open')) {
      navLinks.classList.remove('open');
      navToggle.classList.remove('active');
    }
  });
});

// Update nav links active class based on current page URL
document.querySelectorAll('.nav-links a').forEach(link => {
  if (link.href === window.location.href || link.href === window.location.href.split('#')[0]) {
    link.classList.add('active');
  } else {
    link.classList.remove('active');
  }
});

// // Learn More button alert (only on Home page)
// const learnMoreBtn = document.getElementById('learnMoreBtn');
// if(learnMoreBtn){
//   learnMoreBtn.addEventListener('click', () => {
//     alert('Welcome to Ion Plus Labs! Explore our innovative research and services.');
//   });
// }

// // Contact form basic validation and submission simulation (on Contact page)
// const contactForm = document.getElementById('contactForm');
// if(contactForm){
//   const responseMsg = document.getElementById('responseMsg');
//   contactForm.addEventListener('submit', (e) => {
//     e.preventDefault();
//     responseMsg.textContent = '';
//     responseMsg.className = 'response-message';
  
//     const name = contactForm.name.value.trim();
//     const email = contactForm.email.value.trim();
//     const message = contactForm.message.value.trim();
  
//     if (!name) {
//       responseMsg.textContent = 'Please enter your name.';
//       responseMsg.classList.add('error');
//       contactForm.name.focus();
//       return;
//     }
//     if (!email || !validateEmail(email)) {
//       responseMsg.textContent = 'Please enter a valid email.';
//       responseMsg.classList.add('error');
//       contactForm.email.focus();
//       return;
//     }
//     if (!message) {
//       responseMsg.textContent = 'Please enter your message.';
//       responseMsg.classList.add('error');
//       contactForm.message.focus();
//       return;
//     }
  
//     // Simulate successful submission
//     responseMsg.textContent = 'Thank you for reaching out! We will get back to you soon.';
//     responseMsg.classList.add('success');
//     contactForm.reset();
//   });
// }

// function validateEmail(email){
//   // Basic email regex validation
//   const re = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
//   return re.test(String(email).toLowerCase());
// }


// --- Slideshow Auto Play and Controls for homepage ---
(() => {
  const slides = document.querySelectorAll('.slide');
  const dots = document.querySelectorAll('.dot');
  const prevBtn = document.querySelector('.prev');
  const nextBtn = document.querySelector('.next');
  if (!slides.length) return;  // Exit if no slides found (non-home pages)

  let currentIndex = 0;
  let slideInterval;
  const intervalTime = 5000;

  function showSlide(index) {
    if (index >= slides.length) index = 0;
    if (index < 0) index = slides.length - 1;
    slides.forEach((slide, i) => {
      slide.classList.toggle('active', i === index);
    });
    dots.forEach((dot, i) => {
      dot.classList.toggle('active', i === index);
    });
    currentIndex = index;
  }

  function nextSlide() {
    showSlide(currentIndex + 1);
  }
  function prevSlide() {
    showSlide(currentIndex - 1);
  }
  function startSlideshow() {
    slideInterval = setInterval(nextSlide, intervalTime);
  }
  function stopSlideshow() {
    clearInterval(slideInterval);
  }

  nextBtn.addEventListener('click', () => {
    nextSlide();
    stopSlideshow();
    startSlideshow();
  });
  prevBtn.addEventListener('click', () => {
    prevSlide();
    stopSlideshow();
    startSlideshow();
  });
  dots.forEach(dot => {
    dot.addEventListener('click', (e) => {
      const index = parseInt(e.target.dataset.slide);
      showSlide(index);
      stopSlideshow();
      startSlideshow();
    });
    dot.addEventListener('keydown', e => {
      if (e.key === 'Enter' || e.key === ' ') {
        e.preventDefault();
        const index = parseInt(e.target.dataset.slide);
        showSlide(index);
        stopSlideshow();
        startSlideshow();
      }
    });
  });

  showSlide(currentIndex);
  startSlideshow();
})();


// gallery
// Get the elements with class="column"
var elements = document.getElementsByClassName("column");

// Declare a loop variable
var i;

// Full-width images
function one() {
    for (i = 0; i < elements.length; i++) {
    elements[i].style.msFlex = "100%";  // IE10
    elements[i].style.flex = "100%";
  }
}

// Two images side by side
function two() {
  for (i = 0; i < elements.length; i++) {
    elements[i].style.msFlex = "50%";  // IE10
    elements[i].style.flex = "50%";
  }
}

// Four images side by side
function four() {
  for (i = 0; i < elements.length; i++) {
    elements[i].style.msFlex = "25%";  // IE10
    elements[i].style.flex = "25%";
  }
}

// Add active class to the current button (highlight it)
var header = document.getElementById("myHeader");
var btns = header.getElementsByClassName("btn");
for (var i = 0; i < btns.length; i++) {
  btns[i].addEventListener("click", function() {
    var current = document.getElementsByClassName("active");
    current[0].className = current[0].className.replace(" active", "");
    this.className += " active";
  });
}




