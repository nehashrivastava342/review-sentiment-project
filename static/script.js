function predict(){

let review = document.getElementById("review").value;

fetch("http://127.0.0.1:5000/predict",{

method:"POST",

headers:{
"Content-Type":"application/json"
},

body:JSON.stringify({
review:review
})

})
.then(response=>response.json())
.then(data=>{

document.getElementById("result").innerHTML=data.prediction

})

}