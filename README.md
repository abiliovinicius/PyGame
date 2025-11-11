# 🎮 Pacote Jogos Retrô em Python (Pygame)

Um conjunto de jogos clássicos recriados em **Python com Pygame**, projetados para estudo, diversão e nostalgia.  
Cada jogo foi desenvolvido com foco em lógica, colisões, sons retrô e controle fluido.  

## 🕹️ Jogos incluídos

| Jogo | Gênero | Descrição |
|------|---------|-----------|
| 🏓 **Pong Retrô** | Esporte / Reflexo | O clássico Pong com sons retrô e placar dinâmico. |
| 🐍 **Snake Game** | Arcade / Reflexo | Coma as maçãs, cresça e evite colidir com o próprio corpo! |
| 🐦 **Flappy Bird Clone** | Arcade / Precisão | Controle o passarinho e evite os canos. Física e sons fiéis ao original. |
| 🚀 **Space Shooter** | Ação / Reflexo | Controle sua nave, destrua inimigos e desvie de tiros em ritmo acelerado. |

---

## 📂 Estrutura de pastas
Jogos_Python/
│
├── pong_jogo/
│ ├── pong.py
│ └── sons/
│ ├── 4391__noisecollector__pongblipf5.wav
│ ├── 4390__noisecollector__pongblipf4.wav
│ ├── ...
│
├── snake/
│ └── snake.py
│
├── flappy_bird/
│ ├── flappy.py
│ └── imagens/
│ ├── bird.png
│ ├── pipe.png
│ ├── bg.png
│
├── space_shooter/
│ ├── shooter.py
│ └── assets/
│ ├── player.png
│ ├── enemy.png
│ ├── laser.wav
│
└── README.md


---

## ⚙️ Requisitos

Antes de rodar, instale o **Pygame** (testado com Python 3.11+):

```bash
pip install pygame

🚀 Como jogar

Cada jogo pode ser executado diretamente via terminal:

python pong_jogo/pong.py
python snake/snake.py
python flappy_bird/flappy.py
python space_shooter/shooter.py

🎮 Controles
Ação	Pong	Snake	Flappy Bird	Space Shooter
Mover para cima	W / ↑	↑	Espaço	↑
Mover para baixo	S / ↓	↓	-	↓
Mover para esquerda	-	←	-	←
Mover para direita	-	→	-	→
Atirar	-	-	-	Barra de Espaço
Reiniciar / Start	Enter	Enter	Enter	Enter
Sair	Esc	Esc	Esc	Esc

💻 Autor

👤 Abílio Vinícius Oliveira Leite
Desenvolvedor, entusiasta de Python, automação e data visualization.
💼 Projeto criado para prática de lógica de jogos e Pygame.

🔗 LinkedIn

🐍 GitHub

🕹️ Divirta-se!

“Programar jogos é criar mundos com linhas de código.”
— Abílio Vinícius
