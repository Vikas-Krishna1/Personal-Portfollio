
document.addEventListener("DOMContentLoaded", () => {
        // ----------------------------------
    // 0. MOBILE NAVIGATION
    // ----------------------------------

    const navToggle = document.querySelector(".nav-toggle");
    const navLinks = document.querySelector(".nav-links");

    if (navToggle && navLinks) {
        function closeNavigation() {
            navToggle.setAttribute("aria-expanded", "false");
            navToggle.setAttribute("aria-label", "Open navigation menu");
            navLinks.classList.remove("is-open");
        }

        navToggle.addEventListener("click", () => {
            const isExpanded =
                navToggle.getAttribute("aria-expanded") === "true";

            navToggle.setAttribute("aria-expanded", String(!isExpanded));
            navToggle.setAttribute(
                "aria-label",
                isExpanded ? "Open navigation menu" : "Close navigation menu"
            );

            navLinks.classList.toggle("is-open", !isExpanded);
        });

        navLinks.querySelectorAll("a").forEach(link => {
            link.addEventListener("click", closeNavigation);
        });

        document.addEventListener("keydown", event => {
            if (event.key === "Escape") {
                closeNavigation();
            }
        });

        window.addEventListener("resize", () => {
            if (window.innerWidth > 800) {
                closeNavigation();
            }
        });
    }
    const reducedMotion = window.matchMedia(
        "(prefers-reduced-motion: reduce)"
    ).matches;

    // ----------------------------------
    // 1. SCROLL PROGRESS
    // ----------------------------------

    const progressBar = document.querySelector(".scroll-progress-bar");

    function updateScrollProgress() {
        if (!progressBar) return;

        const scrollableHeight =
            document.documentElement.scrollHeight - window.innerHeight;

        const progress = scrollableHeight > 0
            ? (window.scrollY / scrollableHeight) * 100
            : 0;

        progressBar.style.width = `${Math.min(progress, 100)}%`;
    }

    window.addEventListener("scroll", updateScrollProgress, {
        passive: true
    });

    window.addEventListener("resize", updateScrollProgress);

    updateScrollProgress();


    // ----------------------------------
    // 2. SCROLL REVEAL
    // ----------------------------------

    const revealElements = document.querySelectorAll("[data-reveal]");

    if (reducedMotion || !("IntersectionObserver" in window)) {
        revealElements.forEach(element => {
            element.classList.add("is-visible");
        });
    } else {
        const revealObserver = new IntersectionObserver(
            (entries, observer) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        entry.target.classList.add("is-visible");
                        observer.unobserve(entry.target);
                    }
                });
            },
            {
                threshold: 0.12,
                rootMargin: "0px 0px -40px 0px"
            }
        );

        revealElements.forEach(element => {
            revealObserver.observe(element);
        });
    }


    // ----------------------------------
    // 3. LANGUAGE BAR ANIMATION
    // ----------------------------------

    const languageBars = document.querySelectorAll(
        ".project-language-fill[data-width]"
    );

    if (reducedMotion || !("IntersectionObserver" in window)) {
        languageBars.forEach(bar => {
            bar.style.width = `${bar.dataset.width}%`;
        });
    } else {
        const languageObserver = new IntersectionObserver(
            (entries, observer) => {
                entries.forEach(entry => {
                    if (entry.isIntersecting) {
                        const bar = entry.target;
                        bar.style.width = `${bar.dataset.width}%`;
                        observer.unobserve(bar);
                    }
                });
            },
            {
                threshold: 0.25
            }
        );

        languageBars.forEach(bar => {
            languageObserver.observe(bar);
        });
    }
});
