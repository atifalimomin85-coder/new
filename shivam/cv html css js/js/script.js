let dark = false;

function changeTheme(){

    if(!dark){

        document.body.style.background = "#1e1e1e";
        document.querySelector(".container").style.background = "#2c2c2c";
        document.querySelector(".right").style.color = "white";

        dark = true;

    }else{

        document.body.style.background = "#e4e9f7";
        document.querySelector(".container").style.background = "white";
        document.querySelector(".right").style.color = "black";

        dark = false;
    }
}