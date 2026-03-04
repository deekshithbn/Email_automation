<<<<<<< HEAD
document.addEventListener('DOMContentLoaded', () => {
    const csvFileInput = document.getElementById('csvFile');
    const manualEmails = document.getElementById('manualEmails');
    const parseBtn = document.getElementById('parseBtn');
    const sendBtn = document.getElementById('sendBtn');
    const previewSection = document.getElementById('previewSection');
    const emailList = document.getElementById('emailList');
    const emailCount = document.getElementById('emailCount');
    const loader = document.getElementById('loader');
    const messageBox = document.getElementById('messageBox');

    let parsedEmails = [];

    csvFileInput.addEventListener('change', (e) => {
        const span = e.target.nextElementSibling;
        span.textContent = e.target.files.length > 0 ? e.target.files[0].name : 'Select CSV file';
    });


    const showMessage = (message, type) => {
        messageBox.textContent = message;
        messageBox.className = `message ${type}`;
        messageBox.classList.remove('hidden');
        setTimeout(() => messageBox.classList.add('hidden'), 5000);
    };

    parseBtn.addEventListener('click', async () => {
        const formData = new FormData();

        if (csvFileInput.files.length > 0) {
            formData.append('csv_file', csvFileInput.files[0]);
        }


        formData.append('manual_emails', manualEmails.value);

        try {
            const response = await fetch('/parse-emails', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            parsedEmails = data.emails;

            if (parsedEmails.length > 0) {
                renderEmailList(parsedEmails);
                previewSection.classList.remove('hidden');
                emailCount.textContent = data.count;
            } else {
                showMessage('No valid emails found.', 'error');
                previewSection.classList.add('hidden');
            }
        } catch (error) {
            console.error('Error:', error);
            showMessage('Failed to parse emails.', 'error');
        }
    });

    const renderEmailList = (emails) => {
        emailList.innerHTML = '';
        emails.forEach(email => {
            const li = document.createElement('li');
            li.textContent = email;
            emailList.appendChild(li);
        });
    };

    sendBtn.addEventListener('click', async () => {
        if (parsedEmails.length === 0) return;

        loader.classList.remove('hidden');
        sendBtn.disabled = true;
        messageBox.classList.add('hidden');

        try {
            const response = await fetch('/send-mails', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ emails: parsedEmails })
            });

            const data = await response.json();
            if (data.success) {
                showMessage(data.message, 'success');
                // Optional: clear form
                manualEmails.value = '';
                csvFileInput.value = '';
                previewSection.classList.add('hidden');
            } else {
                showMessage(data.message, 'error');
            }
        } catch (error) {
            showMessage('An error occurred while sending emails.', 'error');
        } finally {
            loader.classList.add('hidden');
            sendBtn.disabled = false;
        }
    });
});
=======
document.addEventListener('DOMContentLoaded', () => {
    const csvFileInput = document.getElementById('csvFile');
    const manualEmails = document.getElementById('manualEmails');
    const parseBtn = document.getElementById('parseBtn');
    const sendBtn = document.getElementById('sendBtn');
    const previewSection = document.getElementById('previewSection');
    const emailList = document.getElementById('emailList');
    const emailCount = document.getElementById('emailCount');
    const loader = document.getElementById('loader');
    const messageBox = document.getElementById('messageBox');

    let parsedEmails = [];

    csvFileInput.addEventListener('change', (e) => {
        const span = e.target.nextElementSibling;
        span.textContent = e.target.files.length > 0 ? e.target.files[0].name : 'Select CSV file';
    });


    const showMessage = (message, type) => {
        messageBox.textContent = message;
        messageBox.className = `message ${type}`;
        messageBox.classList.remove('hidden');
        setTimeout(() => messageBox.classList.add('hidden'), 5000);
    };

    parseBtn.addEventListener('click', async () => {
        const formData = new FormData();

        if (csvFileInput.files.length > 0) {
            formData.append('csv_file', csvFileInput.files[0]);
        }


        formData.append('manual_emails', manualEmails.value);

        try {
            const response = await fetch('/parse-emails', {
                method: 'POST',
                body: formData
            });

            const data = await response.json();
            parsedEmails = data.emails;

            if (parsedEmails.length > 0) {
                renderEmailList(parsedEmails);
                previewSection.classList.remove('hidden');
                emailCount.textContent = data.count;
            } else {
                showMessage('No valid emails found.', 'error');
                previewSection.classList.add('hidden');
            }
        } catch (error) {
            console.error('Error:', error);
            showMessage('Failed to parse emails.', 'error');
        }
    });

    const renderEmailList = (emails) => {
        emailList.innerHTML = '';
        emails.forEach(email => {
            const li = document.createElement('li');
            li.textContent = email;
            emailList.appendChild(li);
        });
    };

    sendBtn.addEventListener('click', async () => {
        if (parsedEmails.length === 0) return;

        loader.classList.remove('hidden');
        sendBtn.disabled = true;
        messageBox.classList.add('hidden');

        try {
            const response = await fetch('/send-mails', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify({ emails: parsedEmails })
            });

            const data = await response.json();
            if (data.success) {
                showMessage(data.message, 'success');
                // Optional: clear form
                manualEmails.value = '';
                csvFileInput.value = '';
                previewSection.classList.add('hidden');
            } else {
                showMessage(data.message, 'error');
            }
        } catch (error) {
            showMessage('An error occurred while sending emails.', 'error');
        } finally {
            loader.classList.add('hidden');
            sendBtn.disabled = false;
        }
    });
});
>>>>>>> 320d8823ff9b45d8c1cfa82b617d8d420f60e0e8
