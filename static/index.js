function defaultProfilePic() {
    $('#profile_pic').attr('src', '../static/default_pics/m.jpg').width(150).height(150);
}

function readURL(input) {
    if (input.files && input.files[0]) {
        var reader = new FileReader();
        reader.onload = function(e) {
            $('#profile_pic').attr('src', e.target.result).width(150).height(150);
        };
        reader.readAsDataURL(input.files[0]);
    } else {
        defaultProfilePic();
    }
}

function generateRandomName() {
    const { uniqueNamesGenerator, adjectives, colors, animals } = window.uniqueNamesGenerator;
    const randomName = uniqueNamesGenerator({
        dictionaries: [adjectives, colors, animals],
        separator: '',
        style: 'capital',
        length: 2
    });
    $('#username').val(randomName);
}

$(document).ready(function() {
    // Set default profile picture and username on page load
    defaultProfilePic();
    generateRandomName();

    // Handle file input change
    $('#profilePic').on('change', function() {
        readURL(this);
    });

    // Handle form submission
    $('#join-form').on('submit', function(e) {
        e.preventDefault(); // Prevent default form submission
        var formData = new FormData(this);

        $.ajax({
            url: '/join', // Flask endpoint
            type: 'POST',
            data: formData,
            processData: false, // Required for FormData with files
            contentType: false, // Required for FormData with files
            success: function(response) {
                if (response.success) {
                    // Redirect to chatting page with username as query parameter
                    window.location.href = '/chat?username=' + encodeURIComponent($('#username').val());
                } else {
                    alert('Error: ' + response.error);
                }
            },
            error: function(xhr, status, error) {
                alert('Submission failed: ' + error);
            }
        });
    });
});


$('#profilePic').on('change', function(e){
  const file = e.target.files && e.target.files[0];
  if(!file) { $('#profile_pic').hide(); return; }
  const url = URL.createObjectURL(file);
  $('#profile_pic').attr('src', url).show().on('load', ()=> URL.revokeObjectURL(url) );
});


document.getElementById('joinForm').addEventListener('submit', async (e) => {
            e.preventDefault();
            const formData = new FormData(e.target);
            const response = await fetch('/join', {
                method: 'POST',
                body: formData
            });
            const data = await response.json();
            if (data.success) {
                window.location.href = data.redirect;
            } else {
                alert(data.error);
            }
        });