document.addEventListener("DOMContentLoaded", () => {
    const savedFavorites = new Set(JSON.parse(localStorage.getItem("homequest-favorites") || "[]"));

    document.querySelectorAll("[data-favorite]").forEach((button) => {
        const houseId = button.dataset.favorite;
        button.setAttribute("aria-pressed", String(savedFavorites.has(houseId)));

        button.addEventListener("click", () => {
            if (savedFavorites.has(houseId)) {
                savedFavorites.delete(houseId);
            } else {
                savedFavorites.add(houseId);
            }
            button.setAttribute("aria-pressed", String(savedFavorites.has(houseId)));
            localStorage.setItem("homequest-favorites", JSON.stringify([...savedFavorites]));
        });
    });

    document.querySelectorAll("img[data-fallback]").forEach((image) => {
        image.addEventListener("error", () => {
            image.src = image.dataset.fallback;
            image.removeAttribute("data-fallback");
        }, { once: true });
    });

    const sortSelect = document.querySelector(".sort-control select");
    if (sortSelect) {
        sortSelect.addEventListener("change", () => {
            document.querySelector("#sort-form").requestSubmit();
        });
    }
});