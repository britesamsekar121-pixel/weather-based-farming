console.log("Premium UI Loaded");

function getLocation() {
    if (!navigator.geolocation) {
        alert("Geolocation is not supported by this browser.");
        return;
    }

    navigator.geolocation.getCurrentPosition(async (position) => {
        let lat = position.coords.latitude;
        let lon = position.coords.longitude;

        try {
            let res = await fetch(`/get_city?lat=${lat}&lon=${lon}`);
            if (!res.ok) {
                throw new Error(`HTTP error! status: ${res.status}`);
            }
            let data = await res.json();

            if (data.city) {
                document.getElementById("city").value = data.city;
                alert("Location detected: " + data.city);
            } else {
                alert("Could not determine city from location.");
            }
        } catch (error) {
            console.error("Error fetching city:", error);
            alert("Error getting location. Please enter city manually.");
        }
    }, (error) => {
        console.error("Geolocation error:", error);
        let message = "Location access denied or unavailable.";
        if (error.code === error.PERMISSION_DENIED) {
            message = "Location permission denied. Please allow location access.";
        }
        alert(message);
    });
}