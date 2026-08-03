const fill = document.getElementById("progressFill");

let width = 0;

const timer = setInterval(() => {
    width++;

    fill.style.width = width + "%";

    if (width >= 100) {
        clearInterval(timer);

        window.location.href = "index.html";
    }

}, 50);
