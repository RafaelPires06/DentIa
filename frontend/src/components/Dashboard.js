import { useEffect, useState } from "react";

export default function Dashboard() {
  const [exams, setExams] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/exams")
      .then((r) => r.json())
      .then(setExams);
  }, []);

  return (
    <div>
      {exams.map((e) => (
        <div key={e.id}>
          <img src={`http://localhost:8000/${e.image}`} width="150" />
          <pre>{e.result}</pre>
        </div>
      ))}
    </div>
  );
}
