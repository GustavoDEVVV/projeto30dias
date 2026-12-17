// const response = await fetch(
//     "http://127.0.0.1:5000/api/links"
// );

// O JavaScript envia uma requisicao HTTP e aguarda uma resposta do servidor.
// Mas existe uma pegadinha importante! O fetch() nao considera automaticamente um HTTP 404 ou 500 como erro de conexão.

// por exemplo:

// 200 - Resolvida
// 201 resolvida 
// 400 - resolvida 
// 404 - resolvida 
// 500 - resolvida 

// ou seja mesmo quando o backend retorna um erro o fetch pode entrer normalmente no try, mas pra contornar isso existe o response.ok
// ele retorna true pra http entre 200 e 299, false para os demais.


// async function buscarLinks() {
//     try {
//         const response = await fetch(
//             "http://127.0.0.1:5000/api/links"
//         );

//         if (!response.ok) {
//             throw new Error("Erro HTTP: " + response.status);
//         }

//         const data = await response.json();

//         console.log(data);

//     } catch (error) {
//         console.error("Falha na requisicao:", error);
//     }
// }

// buscarLinks();

// 1. fetch() realiza a requisição.
// 2. response.ok verifica se a resposta HTTP foi bem-sucedida.
// 3. throw new Error() lança um erro caso a resposta não seja satisfatória.
// 4. response.json() converte o corpo da resposta para um objeto JavaScript.
// 5. catch() captura erros lançados ou falhas de conexão.

// Existem dois tipos de falha que devemos tratar:

// Erro HTTP: o servidor respondeu, mas informou que a operação não foi bem-sucedida. Exemplo: 404 ou 500.
// Erro de rede: não conseguimos obter uma resposta do servidor. Exemplo: Flask desligado ou conexão indisponível.


// async function testarAPI() {
//     try {
//         const response = await fetch(
//             "https://jsonplaceholder.typicode.com/usuarios-inexistentes"
//         );

//         console.log("Status:", response.status);
//         console.log("OK:", response.ok);

//         if (!response.ok) {
//             throw new Error("Recurso não encontrado!");
//         }

//         const data = await response.json();
//         console.log(data);

//     } catch (error) {
//         console.error("Erro:", error.message);
//     }
// }""

// testarAPI();

async function buscarUsuarios() {
    try {
        const response = await fetch("https://jsonplaceholder.typicode.com/users");

        if (!response.ok) {
            throw new Error("Error HTTP: " + response.status);
        }

        const data = await response.json();
        data.forEach((usuario) => {
            console.log("Nome:", usuario.name);
        });
    } catch (erro) {
        console.error("Erro:", erro.message);
    }
}

buscarUsuarios();