function bookclick(){
    document.getElementById("btnBook").style.display="none";
    document.getElementById("summary").style.display="block";
    document.getElementById("lblmovie").textcontent=document.getelmentbyid ("istmovie").value;
    document.getElementById("lblDate").textcontent=document.getelmentbyid ("lblDate").value;
    document.getElementById("lblcinema").textcontent=document.getelemntby("istcinema").value;
    document.getElementById("lblTiming").textcontent=document.getelemntby("istTiming").value;
    movieName=document.getElemntByid("istmovie").value;
    imgposter=document.getElementById("imgposter");
    if(movieName==="The Odyssey"){
        imgposter.src="../public/images/odyssey.png";
    }else{
        imgposter.src="../public/images/spiderman.png";
    }

    }
    function modifyclick(){
        document.getElementById("heading").innerHTML="modify booking";
        document.getElementById("modalbutton").innerHTML="save";
        document.getElementById("modalbutton").className="btn btn-sucess";

    }

