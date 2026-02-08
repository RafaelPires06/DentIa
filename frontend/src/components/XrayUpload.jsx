import { useState } from "react";

export default function UploadXray() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);

  const handleUpload = async () => {
    if (!file) return;

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://127.0.0.1:8000/upload-xray", {
        method: "POST",
        body: formData,
      });

      const data = await response.json(); // Aqui pega o JSON do backend
      setResult(data);
    } catch (err) {
      console.error("Erro ao enviar radiografia:", err);
    }
  };

  return (
    <div>
      <input type="file" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={handleUpload}>Enviar</button>

      {result && <pre>{JSON.stringify(result, null, 2)}</pre>}
    </div>
  );
}
