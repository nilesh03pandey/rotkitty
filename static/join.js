function generateRandomName() {
    const { uniqueNamesGenerator, adjectives, colors, animals } = window.uniqueNamesGenerator;
    const randomName = uniqueNamesGenerator({
        dictionaries: [adjectives, colors, animals],
        style: 'capital',
        separator: '',
    });
    document.getElementById('username').value = randomName;
}

document.getElementById('profilePic').addEventListener('change', function (e) {
    const reader = new FileReader();
    reader.onload = function (event) {
        const img = document.getElementById('profile_pic');
        img.src = event.target.result;
        img.style.display = 'block';
    };
    reader.readAsDataURL(e.target.files[0]);
});


document.addEventListener('DOMContentLoaded', () => {
  const profilePicInput = document.getElementById('profilePic');
  const profilePicImg = document.getElementById('profile_pic');

  // Ensure default image is set (optional, if HTML src is already set)
  if (!profilePicImg.src || profilePicImg.src === window.location.href) {
    profilePicImg.src = '../static/default_profile.png';
  }

  // Handle file input change
  profilePicInput.addEventListener('change', (event) => {
    const file = event.target.files[0];
    if (file) {
      const reader = new FileReader();
      reader.onload = (e) => {
        profilePicImg.src = e.target.result; // Update image with uploaded file
      };
      reader.readAsDataURL(file);
    }
  });
});