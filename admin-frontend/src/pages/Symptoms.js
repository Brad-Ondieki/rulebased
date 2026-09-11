import { useState, useEffect } from "react";
import "../App.css";

function Symptoms(){

	const[newSymptoms, setnewSymptoms] = useState("");
	const[symptoms, setSymptoms] = useState([]);

	async function addSymptoms(){

		const symptom = newSymptoms.trim().toLowerCase()

		if (symptom === "" ){

			alert("enter symptom!");
			return;

		}

		try{

			const response = await fetch(

				"http://127.0.0.1:5000/symptoms",

				{

					method: "POST",

					headers: {

						"content-type":"application/json"

					},

					body: JSON.stringify({

						symptom: symptom

					})

				}

			);

			if(!response.ok){

                        const error = await response.json();
                        alert(error.message);
                        return;

			}

			await loadSymptoms();
			setnewSymptoms("");

		}

		catch(error){

			console.log(error);
			alert("unable to communicate with the server");

		}

	}


	async function deleteSymptoms(id){

		try{

			const response = await fetch(

				`http://127.0.0.1:5000/symptoms/${id}`,
				{

					method: "DELETE"

				}

			);

			if(!response.ok){

				const error = await response.json();
				alert(error.message);
				return;
			}

			await loadSymptoms();


		}

		catch(error){

			console.error(error)
			alert("Unable to communicate with server!");

		}

	}


	async function loadSymptoms(){

		try{

			const response = await fetch("http://127.0.0.1:5000/symptoms");
			const data = await response.json();
			setSymptoms(data);

		}

		catch(error) {


			console.error(error);
			console.error("Error loading symptoms:", error);

		}

	}
	useEffect(() => {loadSymptoms();}, []);

	return(

		<div classname = "container">

			<h2> New symptoms </h2>

			<input

				type = "text"
				value = {newSymptoms}
				onChange = {(event) => setnewSymptoms(event.target.value)}

			/>

			<button onClick = {addSymptoms}> add Symptoms </button>

			<h2>Curreent symptoms</h2>

			<ul>

				{symptoms.map((symptom) => (

					<li key = {symptom.id}>

						{symptom.symptom}
						<button onClick = {() => deleteSymptoms(symptom.id) }> delete </button>

					</li>

				))}

			</ul>

		</div>

	)
}
export default Symptoms;
