// Typing + Deleting Effect - About Page Only
const typingElement = document.getElementById("typing-text");
if (typingElement) {
  const texts = ["Somto Kingdavid", "A Web Developer", "BLOVA TECH FOUNDER"];
  let textIndex = 0;
  let charIndex = 0;
  let isDeleting = false;
  function typeEffect() {
    const currentText = texts[textIndex];
    if (isDeleting) { charIndex--; } else { charIndex++; }
    typingElement.textContent = currentText.substring(0, charIndex);
    let speed = isDeleting ? 50 : 100;
    if (!isDeleting && charIndex === currentText.length) {
      speed = 1500; isDeleting = true;
    } else if (isDeleting && charIndex === 0) {
      isDeleting = false;
      textIndex = (textIndex + 1) % texts.length;
      speed = 500;
    }
    setTimeout(typeEffect, speed);
  }
  typeEffect();
}

// Skill Bar Fill On Load
window.addEventListener("load", () => {
  document.querySelectorAll(".fill").forEach(bar => {
    const w = bar.getAttribute("data-width");
    setTimeout(() => { bar.style.width = w + "%"; }, 300);
  });
});

// Hamburger Menu - Phone Only
const menuBtn = document.querySelector(".menu-btn");
const navLinks = document.querySelector(".nav-links");
if (menuBtn && navLinks) {
  menuBtn.addEventListener("click", () => {
    navLinks.classList.toggle("open");
  });
  navLinks.querySelectorAll("a").forEach(link => {
    link.addEventListener("click", () => {
      navLinks.classList.remove("open");
    });
  });
}