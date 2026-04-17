const API = "/api/users/";

function loadUsers() {
    fetch(API)
    .then(res => res.json())
    .then(data => {
        let html = "";
        data.forEach(user => {
            html += `
            <div>
                ${user.name} - ${user.email}
                <button onclick="deleteUser(${user.id})">Delete</button>
            </div>`;
        });
        document.getElementById("userList").innerHTML = html;
    });
}

function addUser() {
    const name = document.getElementById("name").value;
    const email = document.getElementById("email").value;

    fetch(API, {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({name, email})
    }).then(() => loadUsers());
}

function deleteUser(id) {
    fetch(API + id, { method: "DELETE" })
    .then(() => loadUsers());
}

loadUsers();