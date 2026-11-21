function loadcategories() {
    var lstCategories = document.getElementById("lstCategories");
    fetch("https://fakestoreapi.com/products/categories")
        .then(function (response) {
            return response.json();
        })
        .then(function (categories){
            categories.unshift("all");
            catagories.map(function (category){
                var option = document.createElement("option");
                option.value = category;
                option.text = category.toUpperCase();
                lstCategories.appendChild(option);
            })
            })
        }
        function loadproducts() {
            fetch(url)
            .then(function (response) {
                return response.json();
            })
            .then(function (products){
                document.querySelector("main").innerHTML = "";
                products.map(function (product){
                    var div = document.createElement("div");
                    div.className = "card m-2 p-2";
                    div.style.width="200px";
                    div.innerHTML = `
                    <img src="${product.image}" class="card-img-top" height="100px">
                    <div class="card-header overflow-auto" style="height: 100px">
                        ${product.title}
                        </div>
                        <div class="card-body">
                            <dl>
                                <dt>Price</dt>
                                <dd>${product.price}</dd>
                                <dt>Rating</dt>
                                <dd>${product.rating.rate} <span class=" bi bi-star-fill text-sucess"></span>
                                    </dd>
                                    </dl>
                                    <div class="card-footer">
                                        <button onclick="addtocart(${product.id})" class="btn btn-waring w-10 bi bi-cart3">Add to cart</button>
                                        </div>
                                        `;
                                        document.querySelector("main").appendChild(div);
                                    })
                                })
                            }
                            let cartitems=[];

                            function GetCartCount(){
                            document.getElementById("lblCartCount").innerHTML = cartitems.length;
                            }
                            function addtocartclick(id){
                                fetch(`https://fakestoreapi.com/products/${id}`)
                                .then(function (response) {
                                    return response.json();
                                })
                                .then(function (product){
                                    cartitems.push(product);
                                    alert(`${product.title}\n Added to cart`);
                                    GetCartCount();
                                })
                            }
                            function bodyload() {
                                loadcategories();
                                GetCartCount();
                                LoadProducts(`https://fakestoreapi.com/products`);
                            }
                            function categorychange() {
                                let categoryName = document.getElementById("lstCategories").value;
                                if(categoryName==='all'){
                                    LoadProducts(`https://fakestoreapi.com/products`);
                                }
                                else{
                                    LoadProducts(`https://fakestoreapi.com/products/category/${categoryName}`);
                                }
                            }
                            function showCartitems() {
                                document.querySelector("main").innerHTML = "";
                                cartitems.map(function (product){
                                    var tr=document.createElement("tr");
                                    var tdTitle=document.createElement("td");
                                    var tdPreviwe=document.createElement("td");
                                    tdTitle.textContent=item.title;
                                    tdPreview.innerHTML=`<img src="${item.image}" height="50" width="50">`;
                                    tr.appendChild(tdTitle);
                                    tr.appendChild(tdPreview);
                                    document.querySelector("table tbody").appendChild(tr);

                                })
                            }



    
                    


                            
            