import React,{useEffect,useState} from "react"

function App(){

const [risk,setRisk]=useState(0)

useEffect(()=>{

fetch("http://localhost:8000/risk")
.then(r=>r.json())
.then(d=>setRisk(d.risk))

},[])

return (

<div>

<h1>Hydro Risk Dashboard</h1>

<h2>Current risk: {risk}</h2>

</div>

)

}

export default App