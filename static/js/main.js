// Dados dos herdeiros e suas referências bíblicas
const dadosFilhos = {
    amnom: {
        nome: "Amnom",
        relacao: 40, 
        cor: "#C62828", // Vermelho para trajetórias trágicas
        historia: "O primogênito de Davi. Sua história é marcada pela falta de autocontrole e conflitos familiares devastadores.",
        passagem: "2 Samuel 13:1"
    },
    tamar: {
        nome: "Tamar",
        relacao: 60,
        cor: "#9C27B0", // Púrpura para resiliência real
        historia: "Filha de Davi e irmã de Absalão. Representa a busca por dignidade e justiça dentro da casa real.",
        passagem: "2 Samuel 13:19"
    },
    absalao: {
        nome: "Absalão",
        relacao: 30,
        cor: "#FF9800", // Laranja para rebelião e carisma
        historia: "Conhecido por sua beleza. Liderou uma rebelião contra o pai, dividindo o reino de Israel.",
        passagem: "2 Samuel 15:1"
    },
    adonias: {
        nome: "Adonias",
        relacao: 50,
        cor: "#795548", // Marrom para ambição terrena
        historia: "Tentou se proclamar rei antes da sucessão oficial, gerando uma crise política no fim da vida de Davi.",
        passagem: "1 Kings 1:5"
    },
    salomao: {
        nome: "Salomão",
        relacao: 95,
        cor: "#D4AF37", // Dourado para sabedoria e sucessão
        historia: "O sucessor escolhido. Pediu sabedoria e construiu o Templo, levando Israel ao seu auge.",
        passagem: "1 Kings 3:5"
    }
};

// 1. Função para buscar texto na API e exibir detalhes
async function abrirDetalhes(idFilho) {
    const filho = dadosFilhos[idFilho];
    if (!filho) return;

    console.log(`Buscando escrituras para ${filho.nome}...`);

    try {
        // Chamada para a rota Flask que conecta à API Bíblica externa
        const resposta = await fetch(`/api/biblia/${filho.passagem}`);
        const dadosBiblia = await resposta.json();

        // Alerta formatado com os dados da API
        alert(
            `📜 ${filho.nome.toUpperCase()}\n` +
            `--------------------------\n` +
            `Contexto: ${filho.historia}\n\n` +
            `Texto Bíblico (${dadosBiblia.referencia}):\n` +
            `"${dadosBiblia.texto.trim()}"`
        );
        
        // Atualiza o gráfico de afinidade
        atualizarGrafico(filho.relacao, filho.nome, filho.cor);

    } catch (erro) {
        console.error("Erro na API:", erro);
        alert("Ops! As crônicas reais estão inacessíveis no momento. Tente novamente em breve.");
    }
}

// 2. Gerador do Gráfico de Relacionamento (Dinâmico)
function atualizarGrafico(nivel, nome, cor) {
    const container = document.getElementById('relacionamento-chart');
    if (!container) return;

    container.innerHTML = `
        <div class="chart-info" style="animation: fadeIn 0.8s ease;">
            <p>Nível de Afinidade de <strong>${nome}</strong> com Davi:</p>
            <div class="progress-bar-bg">
                <div class="progress-fill" style="width: ${nivel}%; background: ${cor};"></div>
            </div>
            <span style="color: ${cor}; font-weight: bold;">${nivel}% de conexão/sucessão</span>
        </div>
    `;
}

// 3. Observador para animações de Scroll na Timeline
const observerOptions = {
    threshold: 0.1
};

const observer = new IntersectionObserver((entries) => {
    entries.forEach(entry => {
        if (entry.isIntersecting) {
            entry.target.classList.add('visible');
            // Opcional: para de observar após animar uma vez
            // observer.unobserve(entry.target);
        }
    });
}, observerOptions);

// Inicializa o observador nos itens da timeline
document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.timeline-item').forEach(item => {
        observer.observe(item);
    });
});