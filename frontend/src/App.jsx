import { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

function App() {

  const [products, setProducts] = useState([]);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  useEffect(() => {

    axios
      .get("http://localhost:5001/api/products")
      .then((response) => {
        setProducts(response.data);
      })
      .catch((error) => {
        console.error(error);
      });

  }, []);

  const askAI = async () => {

    if (!question) return;

    try {

      const response = await axios.post(
        "http://localhost:8081/chat",
        {
          question: question
        }
      );

      setAnswer(response.data.answer);

    } catch (error) {

      console.error(error);

      setAnswer("Unable to contact AI Service.");

    }

  };

  return (

    <div className="container">

      <h1>🍹 FreshMart Juice Store</h1>

      <div className="products">

        {products.map((product) => (

          <div className="card" key={product.id}>

            <h2>{product.name}</h2>

            <p>{product.description}</p>

            <p><strong>Price:</strong> ${product.price}</p>

            <p><strong>Stock:</strong> {product.stock}</p>

            <button>Add To Cart</button>

          </div>

        ))}

      </div>

      <hr />

      <div className="chat-section">

        <h2>🤖 FreshMart AI Assistant</h2>

        <input
          className="chat-input"
          type="text"
          placeholder="Ask about products, shipping, returns or payments..."
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
        />

        <button
          className="chat-button"
          onClick={askAI}
        >
          Ask AI
        </button>

        <h3>Answer</h3>

        <div className="answer-box">

          {answer || "Your AI answer will appear here."}

        </div>

      </div>

    </div>

  );

}

export default App;
