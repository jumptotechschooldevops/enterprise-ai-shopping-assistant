const express = require("express");
const cors = require("cors");

const app = express();

app.use(cors());
app.use(express.json());

const products = [
  {
    id: 1,
    name: "Apple Juice",
    price: 1.99,
    stock: 20,
    description: "Fresh apple juice"
  },
  {
    id: 2,
    name: "Orange Juice",
    price: 2.49,
    stock: 15,
    description: "Fresh orange juice"
  },
  {
    id: 3,
    name: "Mango Juice",
    price: 3.99,
    stock: 8,
    description: "Sweet mango juice"
  },
  {
    id: 4,
    name: "Banana Juice",
    price: 2.99,
    stock: 0,
    description: "Banana smoothie"
  }
];

app.get("/", (req, res) => {
  res.json({
    message: "FreshMart Backend Running"
  });
});

app.get("/api/products", (req, res) => {
  res.json(products);
});

app.get("/api/products/:id", (req, res) => {
  const product = products.find(
    p => p.id == req.params.id
  );

  if (!product) {
    return res.status(404).json({
      message: "Product not found"
    });
  }

  res.json(product);
});

const PORT = 5001;

app.listen(PORT, () => {
  console.log(`Backend running on port ${PORT}`);
});
