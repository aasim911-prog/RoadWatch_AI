document.addEventListener('DOMContentLoaded', () => {
    setupDetection('image');
    setupDetection('video');
});

function setupDetection(type) {
    const dropArea = document.getElementById(`${type}-upload-area`);
    const fileInput = document.getElementById(`${type}-input`);
    const loader = document.getElementById(`${type}-loader`);
    const resultContainer = document.getElementById(`${type}-result`);

    // Trigger file input on click
    dropArea.addEventListener('click', () => fileInput.click());

    // Drag & Drop events
    ['dragenter', 'dragover', 'dragleave', 'drop'].forEach(eventName => {
        dropArea.addEventListener(eventName, preventDefaults, false);
    });

    function preventDefaults(e) {
        e.preventDefault();
        e.stopPropagation();
    }

    ['dragenter', 'dragover'].forEach(eventName => {
        dropArea.addEventListener(eventName, () => dropArea.classList.add('dragover'), false);
    });

    ['dragleave', 'drop'].forEach(eventName => {
        dropArea.addEventListener(eventName, () => dropArea.classList.remove('dragover'), false);
    });

    dropArea.addEventListener('drop', (e) => {
        const dt = e.dataTransfer;
        const files = dt.files;
        handleFiles(files, type);
    });

    fileInput.addEventListener('change', () => {
        handleFiles(fileInput.files, type);
    });

    function handleFiles(files, type) {
        if (files.length > 0) {
            uploadFile(files[0], type);
        }
    }

    async function uploadFile(file, type) {
        // Show loader, hide previous results
        loader.classList.remove('hidden');
        resultContainer.classList.add('hidden');
        dropArea.classList.add('hidden'); // Optional: hide upload area or just keep it

        const formData = new FormData();
        formData.append('file', file);

        try {
            const endpoint = type === 'image' ? 'http://localhost:8000/detect-image' : 'http://localhost:8000/detect-video';

            const response = await fetch(endpoint, {
                method: 'POST',
                body: formData
            });

            if (!response.ok) {
                throw new Error(`Error: ${response.statusText}`);
            }

            const data = await response.json();

            displayResult(data, type);
        } catch (error) {
            console.error(error);
            alert('An error occurred during processing. Check console for details.');
        } finally {
            loader.classList.add('hidden');
            dropArea.classList.remove('hidden');
        }
    }

    function displayResult(data, type) {
        resultContainer.classList.remove('hidden');

        // Clear previous outputs
        const mediaWrapper = document.querySelector(`#${type}-result .media-wrapper`);
        mediaWrapper.innerHTML = '';

        if (type === 'image') {
            const img = document.createElement('img');
            img.src = data.output_url;
            img.alt = "Processed Image";
            img.id = "image-output";
            mediaWrapper.appendChild(img);

            document.getElementById('img-vehicles').textContent = data.summary.Vehicles;
            document.getElementById('img-humans').textContent = data.summary.Humans;
            document.getElementById('img-animals').textContent = data.summary.Animals;

            updateDetailsList('img-details-list', 'img-details-container', data.summary.details);
        } else {
            const video = document.createElement('video');
            video.src = data.output_url;
            video.controls = true;
            video.autoplay = true;
            video.id = "video-output";
            video.style.maxWidth = "100%";
            video.style.maxHeight = "500px";

            mediaWrapper.appendChild(video);

            document.getElementById('vid-vehicles').textContent = data.summary.Vehicles;
            document.getElementById('vid-humans').textContent = data.summary.Humans;
            document.getElementById('vid-animals').textContent = data.summary.Animals;

            updateDetailsList('vid-details-list', 'vid-details-container', data.summary.details);
        }
    }

    function updateDetailsList(listId, containerId, details) {
        const list = document.getElementById(listId);
        const container = document.getElementById(containerId);
        list.innerHTML = '';

        if (details && Object.keys(details).length > 0) {
            container.classList.remove('hidden');
            for (const [key, value] of Object.entries(details)) {
                if (value > 0) {
                    const li = document.createElement('li');
                    li.innerHTML = `${key}: <span class="badge-count">${value}</span>`;
                    list.appendChild(li);
                }
            }
        } else {
            container.classList.add('hidden');
        }
    }
}
