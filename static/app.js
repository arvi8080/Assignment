document.addEventListener("alpine:init", () => {
    Alpine.data("darkModeToggle", () => ({
        darkMode: JSON.parse(localStorage.getItem("darkMode")) || false,
        toggle() {
            this.darkMode = !this.darkMode;
            localStorage.setItem("darkMode", this.darkMode);
        }
    }));
});
