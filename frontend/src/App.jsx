import { useEffect, useState } from "react";
import axios from "axios";
import "./App.css";

function App() {

  const [products, setProducts] = useState([]);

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

  return (

    <div className="container">

      <h1>🍹 FreshMart Juice Store</h1>

      <div className="products">

        {products.map((product) => (

          <div className="card" key={product.id}>

            <h2>{product.name}</h2>

            <p>{product.description}</p>

            <p>
              <strong>Price:</strong> ${product.price}
            </p>

            <p>
              <strong>Stock:</strong> {product.stock}
            </p>

            <button>Add To Cart</button>

          </div>

        ))}

      </div>

    </div>

  );

}

export default App;