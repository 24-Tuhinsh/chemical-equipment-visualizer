import axios from "axios";

function App() {

  const uploadCSV = (e) => {
    const file = e.target.files[0];
    const formData = new FormData();
    formData.append("file", file);

    axios.post("http://127.0.0.1:8000/api/upload/", formData)
      .then(res => alert("Uploaded Successfully"))
      .catch(err => alert("Error"));
  };

  return (
    <div style={{ padding: "40px" }}>
      <h2>Chemical Equipment Visualizer</h2>
      <input type="file" onChange={uploadCSV} />
    </div>
  );
}

export default App;
