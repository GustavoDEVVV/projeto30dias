// async - E usada antes de uma funcao para indicar que ela trabalha com operacoes assicronas e retorna uma promisse
// await - E utilizada dentro de uma funcao async para aguardar a resolucao de uma Promise antes de continuar a funcao.


async function buscarDados() {
    console.log("1 - Iniciando");

    const resultado = await new Promise((resolve) => {
        setTimeout(() => {
            resolve("Dados recebidos!");
        }, 2000);
    });

    console.log("2 - " + resultado);
    console.log("3 - Finalizado");
}

buscarDados();

console.log("4 - Código externo");

// 1 - Iniciando
// 4 - Codigo externo
// 2 - Dados recebidos!
// 3 - Finalizado

async function verificarAcesso(){

    try{
        const acesso = await new Promise((resolve, reject) => {
            const usuarioTemAcesso = false;
            setTimeout(() => {
                if (usuarioTemAcesso) {
                    resolve("Acesso autorizado!");
                } else {
                    reject(new Error("Acesso negado."));
                }
            }, 2000);
        });

        console.log(acesso);
    } catch (erro) {
        console.error(erro.message);
    } finally {
        console.log("Operação finalizada!");
    }
}

verificarAcesso();