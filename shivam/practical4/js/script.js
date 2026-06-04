function showContent(id){

    let contents = document.querySelectorAll(".content");

    contents.forEach(function(content){
        content.classList.remove("active");
    });

    document.getElementById(id).classList.add("active");
}