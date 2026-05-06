
const user = {
  name: "John",
  age: 25,
  city: "Chennai"
};
// Extract name and age

const {name,age}=user
console.log(name,age)

// Extract first and second values
const numbers = [10, 20, 30, 40];
const [first,second,...rest]=numbers
console.log(first,second,rest)


// Rename title → productName, price → cost
const product = {
  title: "Laptop",
  price: 50000
};
const {title:productName,price:cost}=product
console.log(productName)


