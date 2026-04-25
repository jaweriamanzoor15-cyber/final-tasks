console.log("JS Loaded");
function getRecipes() {
    let input = document.getElementById("ingredients").value;
    let ingredients = input.split(",").map(i => i.trim());

    fetch("/get_recipes", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({ ingredients: ingredients })
    })
    .then(res => res.json())
    .then(data => {
        let results = document.getElementById("results");
        results.innerHTML = "";

        data.recipes.forEach(recipe => {
            let li = document.createElement("li");
            li.innerText = recipe;
            results.appendChild(li);
        });
    });
}
let ingredients = input.split(",").map(i => i.trim().toLowerCase());