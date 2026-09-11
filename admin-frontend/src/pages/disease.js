import { useEffect, useState } from "react";
import "../App.css";
function Diseases() {

    const [newDisease, setNewDiseases] = useState("");
    const [diseases, setDiseases] = useState([]);

    async function add_diseases() {

       const disease = newDisease.trim().toLowerCase()

       if ( disease === "" ){

	    alert("enter disease!");

            return;

	}

       try{

           const response = await fetch(

	         "http://127.0.0.1:5000/diseases",

                  {
                     method: "POST",


                     headers: {

                          "Content-Type":"application/json"

                       },

                     body: JSON.stringify({

                          disease: disease

                      })

                  }

                );

           if (!response.ok){

               const error = await response.json();
               alert(error.message);
               return;
            }

           await loadDiseases();

           setNewDiseases("");

	}


       catch(error){

          console.error(error);

          alert("unable to comunicate with the server");

         }

    }

    async function deleteDisease(id) {

       try{

              const response = await fetch(

               `http://127.0.0.1:5000/diseases/${id}` ,

                {

                      method: "DELETE",

                }

          );

            if (!response.ok){

               const error = await response.json();

               alert(error.message);
               return;

              }


              await loadDiseases();


            }


         catch(error){

          console.error(error);
          alert("unable to connect to the server", error);

         }

    }

    async function loadDiseases() {

        try {

            const response = await fetch("http://127.0.0.1:5000/diseases");

            const data = await response.json();

            setDiseases(data);

        } catch (error) {

            console.error("Error loading diseases:", error);

        }

    }

    useEffect(() => {

        loadDiseases();

    }, []);

   return (

    <div className="container">

        <h1>Disease Administration</h1>


        <h2>New diseases</h2>

            <input
                type = "text"
                value = {newDisease}
                onChange = {(event) => setNewDiseases(event.target.value)}
            />

        <button onClick = {add_diseases}> add disease </button>

        <h2>Current Diseases</h2>

        <ul>

            {diseases.map((disease) => (

                <li key={disease.id}>

                    {disease.disease}

                    <button onClick = {()=> deleteDisease(disease.id)}>delete</button>


                </li>

            ))}

        </ul>

    </div>

   );

}

export default Diseases;
