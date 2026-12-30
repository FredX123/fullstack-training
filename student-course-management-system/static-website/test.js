const btn = document.createElement("div");

function test1() {
    // alert("Hello worlld!");
    // var navLinks = document.querySelectorAll('p');

    // for (var navLink of navLinks) {
    //     navLink.innerHTML = "<div class = \"<a href=\"#\" class=\"btn btn-sm btn-outline-primary\">View</a><a href=\"#\" class=\"btn btn-sm btn-outline-secondary\">Edit</a><a href=\"#\" class=\"btn btn-sm btn-outline-danger\">Delete</a>\"";
    // }


    // var liList = document.querySelectorAll('li.nav-item');
    // for (var li of liList) {
    //     console.log('List item: ' + li.innerHTML);   
    // }

    var container = document.querySelector("#adder")

    var content = document.createElement("div");
    content.setAttribute("class", "card shadow-xl h-100");

    var newTitle = document.createElement("h1");
    newTitle.setAttribute("class", "color-primary");
    newTitle.textContent = "title";

    var sub = document.createElement("p");
    sub.setAttribute("class", "card-title text-body-primary");
    sub.textContent = "sub!";

    container.appendChild(newTitle);
    container.appendChild(sub);
}