// The single source of truth for the game data
export const state = {
    grid: [],         
    monsters: [],
    heros: [],
    buildings: [],
    treasure: [],
    gold: 1000,
    score: 0,
    time_until_next_wave: 0,
    wave_clock: 0,
    heros_left_to_spawn: 0,
    finished: false,
    won: false,
};

export const placeable_buildings = []

// Updates state with whatever data the server sent
export function updateGlobalState(newData) {
    Object.assign(state, newData);
}

export function update_placeable_buildings(newData){
// 1. On vide le tableau actuel sans changer sa référence
    placeable_buildings.length = 0; 
    
    // 2. On ajoute tous les éléments de newData dans le tableau vide
    placeable_buildings.push(...newData);
    
    // 3. IMPORTANT : On redessine le catalogue car les données ont changé
    drawBuildableBuildings();
}


export function drawBuildableBuildings() {
    const grid = document.getElementById("catalog-grid");
    if (!grid) return;

    console.log("buildings!!!!!!!! apagnan")

    // On vide le catalogue actuel avant de le redessiner
    grid.innerHTML = "";
    console.log("batiments !!! ");
    console.log(placeable_buildings);


    placeable_buildings.forEach((building) => {

        console.log("batiments :3 :");
        console.log(building);
        // Création de l'élément conteneur
        const item = document.createElement("div");
        item.className = "catalog-item";

        // Image du sprite (on utilise src car img peut ne pas être encore chargé)
        const img = document.createElement("img");
        img.src = building.src;
        img.width = 32; 
        img.height = 32;

        // Informations (Prix, etc.) - Ajoute ces propriétés dans ton ASSETS si besoin
        const price = document.createElement("div");
        price.className = "price";
        price.innerText = "price: " + building[0].cost[building[0].level - 1];

        const name = document.createElement("div");
        name.style.fontSize = "10px";
        name.innerText = building[0].name;

        
        const hp = document.createElement("div");
        name.style.fontSize = "10px";
        hp.innerText = ("hp: " + building[0].hp);

        // --- AJOUT DE LA DESCRIPTION ---
        const description = document.createElement("div");
        description.className = "desc";
        // On affiche la description, ou un message par défaut si elle manque
        description.innerText = building[1] || "J'aime bcp les tours d'archer et les tomates\n saucisess \n awooo";

        
        // Assemblage
        item.appendChild(img);
        item.appendChild(name);
        item.appendChild(price);
        item.appendChild(description);
        if (hp.innerText != "hp: undefined"){
            item.appendChild(hp);
        }

        // Interaction
        item.onclick = () => {
            console.log(`Bâtiment sélectionné : ${type}`);
            state.selectedBuilding = type; // On stocke le choix dans l'état global
        };

        grid.appendChild(item);
    });
}
