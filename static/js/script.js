
document.addEventListener("DOMContentLoaded", function () {

    // Show selected PDF file name
    const fileInputs = document.querySelectorAll('input[type="file"]');

    fileInputs.forEach(function (input) {
        input.addEventListener("change", function () {
            if (this.files.length > 0) {
                console.log("Selected PDF:", this.files[0].name);
            }
        });
    });

    // Chatbot PDF upload validation
    const uploadForm = document.querySelector(
        'form input[name="action"][value="upload"]'
    )?.closest("form");

    if (uploadForm) {
        uploadForm.addEventListener("submit", function (event) {
            const fileInput = this.querySelector('input[type="file"]');

            if (!fileInput || !fileInput.files.length) {
                event.preventDefault();
                alert("Please select a PDF file.");
            }
        });
    }

    // Chatbot question validation
    const chatForm = document.querySelector(
        'form input[name="action"][value="ask"]'
    )?.closest("form");

    if (chatForm) {
        chatForm.addEventListener("submit", function (event) {
            const question = this.querySelector('input[name="question"]');

            if (!question || !question.value.trim()) {
                event.preventDefault();
                alert("Please enter your question.");
            }
        });
    }

});
