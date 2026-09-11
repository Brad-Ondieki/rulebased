import react, {useState} from "react"
import  "../Dashboard.css"
import Rules from "./Rules"
import Diseases from "./disease"
import Symptoms from "./Symptoms"
function Dashboard(){

	const[currentPage, setcurrentPage] = useState("Dashboard");

	return(

        <div className = "Dashboard">

            <aside>

                <h2>Diagnosis System</h2>

		<nav>
                <button onClick = {() => setcurrentPage("Dashboard")}>Dashboard</button>
                <button onClick = {() => setcurrentPage("diseases")}>Diseases</button>
                <button onClick = {() => setcurrentPage("Symptoms")}>Symptoms</button>
                <button onClick = {() => setcurrentPage("Rules")}>Rules</button>
                <button>Synonyms</button>
		</nav>
            </aside>

            <main>

		{currentPage === "Dashboard" && (


		<>

			<h1>Dashboard</h1>
			<p>Welcome to the administation panel</p>

		</>

		)}

                {currentPage === "Rules" && <Rules />}
		{currentPage === "diseases" && <Diseases />}
		{currentPage === "Symptoms" && <Symptoms />}
            </main>
        </div>
    );
}

export default Dashboard
