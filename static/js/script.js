// 🌟 Page Fade Animation
window.onload = function () {
    document.body.classList.add("fade-in");
};


// 🔔 Click Animation for Buttons
const buttons = document.querySelectorAll("button");

buttons.forEach(btn => {
    btn.addEventListener("click", () => {
        btn.style.transform = "scale(0.9)";
        setTimeout(() => {
            btn.style.transform = "scale(1)";
        }, 150);
    });
});


// 🎯 Highlight Active Navbar Link
const links = document.querySelectorAll("nav a");

links.forEach(link => {
    if (link.href === window.location.href) {
        link.style.color = "#ffcc00";
    }
});


// 🎵 Auto Play Animation Effect (Optional)
const audios = document.querySelectorAll("audio");

audios.forEach(audio => {
    audio.addEventListener("play", () => {
        audio.style.border = "2px solid #00d4ff";
    });

    audio.addEventListener("pause", () => {
        audio.style.border = "none";
    });
});