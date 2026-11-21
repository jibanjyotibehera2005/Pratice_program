function AmountChanged() {
    document.getElementById("txtAmount").value = document.getElementById("rangeAmount").value;
    calculateEMI();
}
function YearChanged(){
    document.getElementById("txtyear").value = document.getElementById("rangeyear").value;
    calculateEMI();
}
function RateChanged(){
    document.getElementById("txtrate").value = document.getElementById("rangerate").value;
    calculateEMI();
}
function calculateEMI() {
    var p=parseInt(document.getElementById("txtAmount").value);
    var r=parseFloat(document.getElementById("txtrate").value)/12/100;
    var n=parseInt(document.getElementById("txtyear").value)*12;
    var E=(p*r*Math.pow(1+r,n))/(Math.pow(1+r,n)-1);
    document.getElementById("lblEMI").innerHTML=`${E.toLocaleString('en-IN', { style: 'currency', currency: 'INR',minimumFractionDigits: 0, maximumFractionDigits: 0 })}`;
}