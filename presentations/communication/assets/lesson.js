const courseNav = document.querySelector(".file-nav");
const lessons = Array.from(courseNav.querySelectorAll('a[href^="day"]'));
const currentLesson = lessons.indexOf(courseNav.querySelector('[aria-current="page"]'));
const directions = { ArrowLeft: -1, ArrowRight: 1 };

document.addEventListener("keydown", (event) => {
  if (event.defaultPrevented || event.altKey || event.ctrlKey || event.metaKey || event.shiftKey) {
    return;
  }

  const direction = directions[event.key];
  if (!direction) {
    return;
  }

  const destination = lessons[currentLesson + direction];
  if (destination) {
    event.preventDefault();
    window.location.assign(destination.href);
  }
});
