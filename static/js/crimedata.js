const api = "/api/crimes";

function formatDateForInput(value) {
    if (!value) return "";

    if (typeof value === "string") {
        const trimmed = value.trim();
        if (!trimmed) return "";

        const isoLike = trimmed.includes(" ") ? trimmed.replace(" ", "T") : trimmed;
        const dateOnly = isoLike.split("T")[0];
        const match = dateOnly.match(/^(\d{4})[-/](\d{1,2})[-/](\d{1,2})$/);

        if (match) {
            const [, year, month, day] = match;
            return `${year}-${month.padStart(2, "0")}-${day.padStart(2, "0")}`;
        }

        const parsed = new Date(isoLike);
        if (!Number.isNaN(parsed.getTime())) {
            return parsed.toISOString().slice(0, 10);
        }

        return trimmed.slice(0, 10);
    }

    if (value instanceof Date) {
        return isNaN(value.getTime()) ? "" : value.toISOString().slice(0, 10);
    }

    return String(value).slice(0, 10);
}

window.onload = () =>{
	document.getElementById("saveBtn").addEventListener("click", saveCrime);
    	document.getElementById("clearBtn").addEventListener("click", clearForm);
	loadCrimes()
    };
async function loadCrimes() {
	const response = await fetch(api);
	if (!response.ok) {
            document.getElementById("crimetable").innerHTML = "<tr><td colspan = '5'> Unable to load crime data.</td></tr>";
            return;
        }

        const crimes = await response.json();
	let output = "";
	crimes.forEach(crime => {
		output +=`
            <tr>
                <td>${crime.id}</td>
                <td>${crime.case_number}</td>
                <td>${crime.date}</td>
                <td>${crime.block}</td>
                <td>${crime.iucr_code}</td>
                <td>${crime.primary_type}</td>
                <td>${crime.description}</td>
                <td>${crime.location_desc}</td>
                <td>${crime.arrest}</td>
                <td>${crime.domestic}</td>
                <td>${crime.beat_num}</td>
                <td>${crime.district_code}</td>
                <td>${crime.ward_no}</td>
                <td>${crime.community_code}</td>
                <td>${crime.fbi_code}</td>
                <td>${crime.x_coordinate}</td>
                <td>${crime.y_coordinate}</td>
                <td>${crime.year}</td>
                <td>${crime.date_of_update}</td>
                <td>${crime.latitude}</td>
                <td>${crime.longitude}</td>
                <td>${crime.location}</td>
                <td>${crime.Month}</td>
                <td>${crime.Day_of_week}</td>
                <td>${crime.Hour}</td>
                <td>
                    <button type="button" class="action-btn edit-btn" onclick="editCrime(${crime.id})">Edit</button>
                    <button type="button" class="action-btn delete-btn" onclick="deleteCrime(${crime.id})">Delete</button>
                </td>
            </tr>
	`;
	});
	document.getElementById("crimetable").innerHTML = output;
}

function clearForm() {
    document.getElementById("id").value = "";
    document.getElementById("case_number").value = "";
    document.getElementById("date").value = "";
    document.getElementById("block").value = "";
    document.getElementById("iucr_code").value = "";
    document.getElementById("primary_type").value = "";
    document.getElementById("description").value = "";
    document.getElementById("location_desc").value = "";
    document.getElementById("arrest").value = "";
    document.getElementById("domestic").value = "";
    document.getElementById("beat_num").value = "";
    document.getElementById("district_code").value = "";
    document.getElementById("ward_no").value = "";
    document.getElementById("community_code").value = "";
    document.getElementById("fbi_code").value = "";
    document.getElementById("x_coordinate").value = "";
    document.getElementById("y_coordinate").value = "";
    document.getElementById("year").value = "";
    document.getElementById("date_of_update").value = "";
    document.getElementById("latitude").value = "";
    document.getElementById("longitude").value = "";
    document.getElementById("location").value = "";
    document.getElementById("Month").value = "";
    document.getElementById("Day_of_week").value = "";
    document.getElementById("Hour").value = "";
    document.getElementById("saveBtn").textContent = "Add Crime";
}

async function saveCrime(event) {
    event.preventDefault();

    const id = document.getElementById("id").value;
    const case_number = document.getElementById("case_number").value.trim();
    const date =document.getElementById("date").value;
    const block =document.getElementById("block").value.trim();
    const iucr_code =parseInt(document.getElementById("iucr_code").value, 10);
    const primary_type =document.getElementById("primary_type").value.trim();
    const description =document.getElementById("description").value.trim();
    const location_desc =document.getElementById("location_desc").value.trim();
    const arrest =document.getElementById("arrest").value.trim().toLowerCase() === "true";
    const domestic =document.getElementById("domestic").value.trim().toLowerCase() === "true";
    const beat_num =parseInt(document.getElementById("beat_num").value, 10);
    const district_code =parseInt(document.getElementById("district_code").value, 10);
    const ward_no =parseInt(document.getElementById("ward_no").value, 10);
    const community_code =parseInt(document.getElementById("community_code").value, 10);
    const fbi_code =document.getElementById("fbi_code").value.trim();
    const x_coordinate =parseFloat(document.getElementById("x_coordinate").value);
    const y_coordinate =parseFloat(document.getElementById("y_coordinate").value);
    const year =parseInt(document.getElementById("year").value, 10);
    const date_of_update =document.getElementById("date_of_update").value;
    const latitude =parseFloat(document.getElementById("latitude").value);
    const longitude =parseFloat(document.getElementById("longitude").value);
    const location =document.getElementById("location").value.trim();
    const Month =parseInt(document.getElementById("Month").value, 10);
    const Day_of_week =document.getElementById("Day_of_week").value.trim();
    const Hour =parseInt(document.getElementById("Hour").value, 10);
   
    const payload = {case_number, date, block, iucr_code, primary_type, description, location_desc, arrest,
		     domestic, beat_num, district_code, ward_no, community_code, fbi_code, x_coordinate, y_coordinate, year, date_of_update, latitude, longitude, location, Month, Day_of_week, Hour}
    const url = id ? `/api/crime/${id}` : api;
    const method = id ? "PATCH":"POST";

    const response = await fetch(url, {
    	method,
        headers: { "Content-Type" :"application/json" },
        body: JSON.stringify(payload)
        });

        if (!response.ok) {
            const error = await response.json().catch(() => ({}));
            alert(error.message || "Unable to save crime data.");
            return;
        }

        clearForm();
        loadCrimes();
}

async function editCrime(id) {

        const response = await fetch(`/api/crime/${id}`);
        if (!response.ok) {
            const error = await response.json().catch(() => ({}));
            alert(error.message || "Unable to load crime data.");
            return;
        }

        const crime = await response.json();
        document.getElementById("id").value = crime.id;
        document.getElementById("case_number").value = crime.case_number;
        document.getElementById("date").value = formatDateForInput(crime.date);
        document.getElementById("block").value = crime.block;
        document.getElementById("iucr_code").value = crime.iucr_code;
        document.getElementById("primary_type").value = crime.primary_type;
        document.getElementById("description").value = crime.description;
        document.getElementById("location_desc").value = crime.location_desc;
        document.getElementById("arrest").value = crime.arrest;
        document.getElementById("domestic").value = crime.domestic;
        document.getElementById("beat_num").value = crime.beat_num;
        document.getElementById("district_code").value = crime.district_code;
        document.getElementById("ward_no").value = crime.ward_no;
        document.getElementById("community_code").value = crime.community_code;
        document.getElementById("fbi_code").value = crime.fbi_code;
        document.getElementById("x_coordinate").value = crime.x_coordinate;
        document.getElementById("y_coordinate").value = crime.y_coordinate;
        document.getElementById("year").value = crime.year;
        document.getElementById("date_of_update").value = formatDateForInput(crime.date_of_update);
        document.getElementById("latitude").value = crime.latitude;
        document.getElementById("longitude").value = crime.longitude;
        document.getElementById("location").value = crime.location;
        document.getElementById("Month").value = crime.Month;
        document.getElementById("Day_of_week").value = crime.Day_of_week;
        document.getElementById("Hour").value = crime.Hour;
        document.getElementById("saveBtn").textContent = "Update Crime";
}

async function deleteCrime(id) {
    if (!confirm("Delete this crime record?")) {
        return;
    }

    
    const response = await fetch(`/api/crime/${id}`, {
        method: "DELETE"
    });

     if (!response.ok) {
         const error = await response.json().catch(() => ({}));
         alert(error.message || "Unable to delete crime data.");
         return;
     }

     loadCrimes();
    
}

    
