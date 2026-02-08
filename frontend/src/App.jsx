import { useState } from "react";

function App() {
  const [file, setFile] = useState(null);
  const [preview, setPreview] = useState(null);
  const [result, setResult] = useState("");

  const upload = async () => {
    if (!file) return;

    const form = new FormData();
    form.append("file", file);

    try {
      const res = await fetch("http://localhost:8000/upload-xray", {
        method: "POST",
        body: form,
      });

      const data = await res.json();
      setResult(JSON.stringify(data, null, 2)); // deixa bonito
    } catch (err) {
      console.error(err);
      setResult("Erro ao analisar a radiografia");
    }
  };

  return (
    <div style={{ padding: 40 }}>
      <h1>Radiografia Odontológica</h1>

      <input
        type="file"
        onChange={(e) => {
          setFile(e.target.files[0]);
          setPreview(URL.createObjectURL(e.target.files[0]));
        }}
      />

      <br />
      <br />

      {preview && <img src={preview} width="300" />}

      <br />
      <br />

      <button onClick={upload}>Analisar</button>

      <pre>{result}</pre>
    </div>
  );
}

export default App;
