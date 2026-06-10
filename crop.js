//Register
async function registerUser() {
  const name = document.getElementById("name").value;
  const email = document.getElementById("email").value;
  const password = document.getElementById("password").value;

  if (!name || !email || !password) {
    alert("Please fill all fields");
    return;
  }

  try {
    const response = await fetch("http://127.0.0.1:8000/api/auth/register", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        name,
        email,
        password,
      }),
    });

    const data = await response.json();

    console.log(data);

    if (response.ok) {
      localStorage.setItem("token", data.token.access_token);

      alert("Registration Successful");

      window.location.href = "login.html";
    } else {
      alert(JSON.stringify(data));
    }
  } catch (error) {
    console.log(error);
    alert("Server Error");
  }
  localStorage.setItem(
  "farmer",
  JSON.stringify({
    name: name,
    email: email,
    village: "",
    district: "",
    state: ""
  })
);
}

function showToast(message, type = "success") {
  const toast = document.getElementById("toast");

  toast.innerHTML = message;

  toast.className = "toast";

  if (type === "error") {
    toast.classList.add("error");
  }

  toast.classList.add("show");

  setTimeout(() => {
    toast.classList.remove("show");
  }, 3000);
}

// LOGIN

async function loginUser() {
  const email = document.getElementById("email").value;

  const password = document.getElementById("password").value;

  if (!email || !password) {
    alert("Please enter Email and Password");
    return;
  }

  try {
    const response = await fetch("http://127.0.0.1:8000/api/auth/login", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({
        email: email,
        password: password,
      }),
    });

    const data = await response.json();

    if (response.ok) {
      localStorage.setItem("token", data.token.access_token);

      alert("Login Successful");

      window.location.href = "dashboard.html";
    } else {
      alert("Invalid Email or Password");
    }
  } catch (error) {
    console.log(error);

    alert("Server Error");
 
 localStorage.setItem(
  "farmer",
  JSON.stringify({
    name: name,
    email: email,
    village: "",
    district: "",
    state: ""
  })
); }
}

// NOTIFICATION

function toggleNotifications() {
  const panel = document.getElementById("notificationPanel");

  if (!panel) return;

  if (panel.style.display === "block") {
    panel.style.display = "none";
  } else {
    panel.style.display = "block";
  }
}

//Dashboard
// Farmer Name

const farmer = JSON.parse(localStorage.getItem("farmer"));

if (farmer) {
  if (document.getElementById("farmerName"))
    document.getElementById("farmerName").innerHTML = farmer.name;

  if (document.getElementById("welcomeName"))
    document.getElementById("welcomeName").innerHTML = farmer.name;
}

function loadFarmerName() {
  const farmer = JSON.parse(localStorage.getItem("farmer"));

  if (!farmer) return;

  if (document.getElementById("welcomeName"))
    document.getElementById("welcomeName").innerHTML = farmer.name;

  if (document.getElementById("farmerName"))
    document.getElementById("farmerName").innerHTML = farmer.name;
}

// Forecast Graph

const ctx = document.getElementById("forecastChart");

if (ctx) {
  new Chart(ctx, {
    type: "line",

    data: {
      labels: ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"],

      datasets: [
        {
          label: "Pest Risk %",

          data: [20, 35, 50, 70, 60, 40, 30],

          borderColor: "#0D530E",

          borderWidth: 3,

          fill: false,
        },
      ],
    },
  });
}

// IMAGE PREVIEW

function previewImage(event) {
  const file = event.target.files[0];

  const reader = new FileReader();

  reader.onload = function (e) {
    document.getElementById("preview").src = e.target.result;

    localStorage.setItem(
      "uploadedImage",
      e.target.result
    );
  };

  reader.readAsDataURL(file);
}

// UPLOAD IMAGE
async function uploadImage() {
  const fileInput = document.getElementById("imageInput");

  if (!fileInput.files.length) {
    showToast("Please Select Image", "error");
    return;
  }

  const token = localStorage.getItem("token");

  const formData = new FormData();
  formData.append("image", fileInput.files[0]);

  try {
    document.getElementById("loader").style.display = "flex";

    const response = await fetch(
      "http://127.0.0.1:8000/api/predict/disease",
      {
        method: "POST",
        headers: {
          Authorization: `Bearer ${token}`,
        },
        body: formData,
      }
    );

    console.log("Status:", response.status);

    const data = await response.json();

    console.log("Data:", data);

    alert(JSON.stringify(data));

    if (response.ok) {
      localStorage.setItem(
        "prediction",
        JSON.stringify(data)
      );

      setTimeout(() => {
        window.location.href = "pest detection.html";
      }, 2000);
    } else {
      document.getElementById("loader").style.display = "none";
    }

  } catch (error) {
    console.log(error);

    document.getElementById("loader").style.display = "none";

    showToast("Prediction Failed", "error");
  }
}

// DETECTION RESULT

const cropImg = document.getElementById("cropImage");

const uploadedImage = localStorage.getItem("uploadedImage");

if (cropImg && uploadedImage) {
  cropImg.src = uploadedImage;
}

function loadPrediction() {
  const prediction = JSON.parse(localStorage.getItem("prediction"));

  if (!prediction) return;

  const diseaseName = document.getElementById("diseaseName");

  const confidence = document.getElementById("confidence");

  const description = document.getElementById("diseaseDescription");

  const recommendations = document.getElementById("recommendations");

  if (diseaseName) diseaseName.innerHTML = prediction.disease_name || "Unknown";

  if (confidence) confidence.innerHTML =
  (prediction.confidence * 100).toFixed(0) + "%";

  if (description)
    description.innerHTML =
      prediction.description || "Disease detected successfully";

  if (recommendations) {
    recommendations.innerHTML = "";

    (prediction.recommendations || []).forEach((item) => {
      recommendations.innerHTML += `<li>${item}</li>`;
    });
  }
}

//Risk Map
if (document.getElementById("map") && typeof L !== "undefined") {
  const map = L.map("map").setView([22.9734, 78.6569], 4);

  L.tileLayer("https://tile.openstreetmap.org/{z}/{x}/{y}.png", {
    maxZoom: 19,
    attribution: "© OpenStreetMap",
  }).addTo(map);

  // India
  L.circle([22.9734, 78.6569], {
    color: "red",
    fillColor: "red",
    fillOpacity: 0.5,
    radius: 500000,
  })
    .addTo(map)
    .bindPopup("India - High Risk");

  // Brazil
  L.circle([-14.235, -51.9253], {
    color: "red",
    fillColor: "red",
    fillOpacity: 0.5,
    radius: 500000,
  })
    .addTo(map)
    .bindPopup("Brazil - High Risk");

  // Australia
  L.circle([-25.2744, 133.7751], {
    color: "orange",
    fillColor: "orange",
    fillOpacity: 0.5,
    radius: 500000,
  })
    .addTo(map)
    .bindPopup("Australia - Medium Risk");

  // Canada
  L.circle([56.1304, -106.3468], {
    color: "green",
    fillColor: "green",
    fillOpacity: 0.5,
    radius: 500000,
  })
    .addTo(map)
    .bindPopup("Canada - Low Risk");
}

async function loadWeather() {

  const token = localStorage.getItem("token");

  try {

    const response = await fetch(
      "http://127.0.0.1:8000/api/weather/forecast",
      {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          "Authorization": `Bearer ${token}`
        },
        body: JSON.stringify({
          latitude: 23.0225,
          longitude: 72.5714
        })
      }
    );

    console.log("Status:", response.status);

    const data = await response.json();

    console.log("Weather Data:", data);

    if (document.getElementById("temp"))
      document.getElementById("temp").innerHTML =
        data.temperature_c + "°C";

    if (document.getElementById("wind"))
      document.getElementById("wind").innerHTML =
        data.windspeed_kmh + " km/h";

    if (document.getElementById("weatherCode"))
      document.getElementById("weatherCode").innerHTML =
        data.weather_code;

  } catch (error) {
    console.log(error);
  }
}

//Auto Call
window.addEventListener("load", () => {
  loadProfile();
  loadFarmerName();

  if (document.getElementById("map")) {
    loadWeather();
  }

  if (document.getElementById("diseaseName")) {
    loadPrediction();
  }
});

//Profile

function loadProfile() {
  const farmer = JSON.parse(localStorage.getItem("farmer"));

  if (!farmer) return;

  if (document.getElementById("farmerName"))
    document.getElementById("farmerName").innerHTML = farmer.name;

  if (document.getElementById("profileName"))
    document.getElementById("profileName").innerHTML = farmer.name;

  if (document.getElementById("farmerEmail"))
    document.getElementById("farmerEmail").innerHTML = farmer.email;

  if (document.getElementById("farmerVillage"))
    document.getElementById("farmerVillage").innerHTML =
      farmer.village || "Not Added";

  if (document.getElementById("farmerDistrict"))
    document.getElementById("farmerDistrict").innerHTML =
      farmer.district || "Not Added";

  if (document.getElementById("farmerState"))
    document.getElementById("farmerState").innerHTML =
      farmer.state || "Not Added";
}

function updateProfile() {
  const farmer = JSON.parse(localStorage.getItem("farmer")) || {};

  farmer.name = document.getElementById("editName").value;
  farmer.email = document.getElementById("editEmail").value;
  farmer.village = document.getElementById("editVillage").value;
  farmer.district = document.getElementById("editDistrict").value;
  farmer.state = document.getElementById("editState").value;

  localStorage.setItem("farmer", JSON.stringify(farmer));

  alert("Profile Updated Successfully");

  loadProfile();
  closeSettings();
}

function openSettings() {
  document.getElementById("settingsModal").style.display = "flex";
}

function closeSettings() {
  document.getElementById("settingsModal").style.display = "none";
}

// LOGOUT

function logout() {
  window.location.href = "index.html";
}

//Sidebar
function openSidebar() {
  document.getElementById("sidebar").classList.toggle("active");
}

//Dashboard Welcome Name

function loadFarmerName() {
  const farmer = JSON.parse(localStorage.getItem("farmer"));

  if (farmer && document.getElementById("welcomeName")) {
    document.getElementById("welcomeName").innerHTML = farmer.name;
  }
}

//Scroll Animation

function reveal() {
  let reveals = document.querySelectorAll(
    ".reveal-left,.reveal-right,.reveal-up,.reveal-zoom",
  );

  for (let i = 0; i < reveals.length; i++) {
    let windowHeight = window.innerHeight;

    let elementTop = reveals[i].getBoundingClientRect().top;

    let visible = 120;

    if (elementTop < windowHeight - visible) {
      reveals[i].classList.add("active");
    }
  }
}

document.addEventListener("DOMContentLoaded", () => {
  const observer = new IntersectionObserver(
    (entries) => {
      entries.forEach((entry) => {
        if (entry.isIntersecting) {
          entry.target.classList.add("show");
        }
      });
    },
    {
      threshold: 0.2,
    },
  );

  document.querySelectorAll(".pipeline-step").forEach((step) => {
    observer.observe(step);
  });
  const heading = document.querySelector(".section-chip");

  if (heading) {
    observer.observe(heading);
  }
});

function reveal() {
  const elements = document.querySelectorAll(
    ".reveal-left,.reveal-right,.reveal-up,.reveal-zoom",
  );

  elements.forEach((el) => {
    const top = el.getBoundingClientRect().top;

    if (top < window.innerHeight - 100) {
      el.classList.add("active");
    }
  });
}

window.addEventListener("load", () => {
  loadProfile();

  loadFarmerName();

  if (document.getElementById("diseaseName")) {
    loadPrediction();
  }
});

window.addEventListener("scroll", reveal);

window.addEventListener("load", reveal);
