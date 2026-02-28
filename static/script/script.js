// script.js

document.addEventListener("DOMContentLoaded", function () {
    // Example: Highlight selected movie
    const movieLinks = document.querySelectorAll("a.movie-link");
    movieLinks.forEach(link => {
        link.addEventListener("mouseover", () => {
            link.style.color = "#007BFF";
        });
        link.addEventListener("mouseout", () => {
            link.style.color = "";
        });
    });

    // Example: Booking form validation
    const bookingForm = document.querySelector("form");
    if (bookingForm) {
        bookingForm.addEventListener("submit", function (event) {
            const seats = document.querySelector("input[name='seats']").value;
            if (seats <= 0) {
                alert("Please select at least 1 seat.");
                event.preventDefault();
            }
        });
    }
});