
document.querySelector('#uploadForm').addEventListener('submit', function(e) {

    e.preventDefault();

    const fileInput = document.querySelector('#imageInput');
    const message = document.querySelector('#message');
    const uploadButton = document.querySelector('.btnupload');

    if (!fileInput.files.length) {
        message.innerText = 'Please select an image.';
        message.style.color = 'red';
        return;
    }

    const formData = new FormData();
    formData.append('image', fileInput.files[0]);

    uploadButton.disabled = true;
    uploadButton.innerText = 'Uploading...';

    fetch('/upload', {
        method: 'POST',
        body: formData
    })

    .then(async response => {
        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || 'Upload failed.');
        }

        return data;
    })

    .then(data => {

        message.innerText = data.message;
        message.style.color = 'green';

        setTimeout(() => {
            window.location.reload();
        }, 1000);

    })

    .catch(error => {

        console.error('Upload error:', error);

        message.innerText = error.message;
        message.style.color = 'red';

        uploadButton.disabled = false;
        uploadButton.innerText = 'Upload Image';

    });

});
