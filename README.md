# Distributed Hash Table (DHT) - Atividade Ponderada

## Introdução

Este projeto implementa uma Distributed Hash Table (DHT) em Python, explorando conceitos fundamentais de sistemas distribuidos que são a base para entender redes blockchain e aplicações descentralizadas.

## O que é uma DHT?

Uma Distributed Hash Table (Tabela de Dispersão Distribuida) é um sistema de armazenamento de dados distribuido entre múltiplos nós (computadores) em uma rede. Cada nó e responsável por armazenar uma parte dos dados, e o sistema usa funções de dispersão (hash) para determinar qual nó deve armazenar cada dado.

Pense em uma DHT como uma grande tabela de dados dividida entre vários computadores, onde cada computador cuida de uma parte especifica dos dados.

## Conexão com Blockchain

Durante o módulo de blockchain no INTELI, estamos estudando vários conceitos que se conectam diretamente com DHT:

### 1. Funcoes de Dispersão (Hash)

Em blockchain, funçõess hash como SHA-256 sao usadas para:
- Criar identificadores unicos para blocos
- Gerar endereços de carteiras
- Garantir integridade dos dados

Na DHT, usamos SHA-256 para:
- Determinar qual no deve armazenar cada dado
- Criar identificadores unicos para nos
- Distribuir dados de forma equilibrada

### 2. Redes Peer-to-Peer (P2P)

Blockchain funciona em uma rede descentralizada onde:
- Não há servidor central
- Cada no (peer) tem igual importância
- Nós podem entrar e sair da rede

A DHT implementa exatamente o mesmo conceito:
- Cada nó armazena parte dos dados
- Não há ponto único de falha
- A rede continua funcionando mesmo se alguns nós saem

### 3. Consenso e Consistência

Em blockchain, protocolos de consenso garantem que todos os nós concordam sobre o estado da rede.

Na DHT, usamos hash consistente para garantir que:
- Todos os nós concordam sobre onde cada dado deve estar
- A mesma chave sempre vai para o mesmo no
- Dados sao redistribuidos automaticamente quando nos entram/saem

### 4. Descentralização

Blockchain e descentralizado - nenhuma entidade controla toda a rede.

A DHT tambem e descentralizada:
- Dados distribuidos entre múltiplos nós
- Nenhum nó tem controle total
- Sistema resiliente a falhas individuais

### 5. Criptografia

Estudamos criptografia no modulo, incluindo funções hash criptograficas.

A DHT usa SHA-256 (mesma funcao do Bitcoin) para:
- Criar identificadores seguros
- Distribuir dados de forma imprevisivel
- Evitar que atacantes prevejam onde dados serão armazenados

## Arquitetura da Implementação

### Classe Node

Representa um nó individual na rede DHT. Cada no:
- Tem um identificador único (node_id)
- Armazena dados em um dicionário (chave-valor)
- Tem um hash calculado com SHA-256

### Classe DHT

Gerencia a rede completa de nós. Responsabilidades:
- Adicionar e remover nós da rede
- Determinar qual nó deve armazenar cada dado
- Redistribuir dados quando a rede muda
- Manter um "anel" ordenado de nós (hash consistente)

## Como funciona o Hash consistente

O hash consistente e a tecnica principal usada na DHT:

1. Cada nó recebe um valor hash baseado em seu ID
2. Cada chave de dado tambem recebe um valor hash
3. Os nós são organizados em um "anel" circular ordenado
4. Uma chave e armazenada no primeiro no cujo hash e maior ou igual ao hash da chave
5. Se nenhum nó tem hash maior, a chave vai para o primeiro nó do anel (circular)

Exemplo:
- Nó A tem hash 1000
- Nó B tem hash 5000  
- Nó C tem hash 9000
- Chave "usuario_1" tem hash 3000
- A chave vai para o No B (primeiro nó com hash >= 3000)

## Os 5 Casos de teste

Desenvolvi 5 testes que exploram aspectos importantes de sistemas distribuídos:

### Teste 1: Redistribuição automática de dados

**O que testa:** Quando um nó sai da rede, seus dados não podem ser perdidos.

**Por que é importante:** Muitos pensariam apenas em testar inserção e recuperação básica. Este teste valida a resiliência do sistema.

**Conexão com blockchain:** Em redes blockchain, quando um peer sai, a rede precisa continuar funcionando. Este teste simula essa situação.

**Como funciona:**
1. Crio 3 nós e insiro 5 dados
2. Removo um nó que contém dados
3. Verifico que TODOS os 5 dados ainda estão acessíveis
4. Isso prova que os dados foram redistribuídos automaticamente

### Teste 2: Consistência de Hash ao longo do tempo

**O que testa:** A mesma chave sempre vai para o mesmo nó (determinismo).

**Por que é importante:** Testa uma propriedade fundamental mas não imediatamente visível - que funções hash são determinísticas.

**Conexão com blockchain:** Funções hash em blockchain devem sempre produzir o mesmo resultado para o mesmo input. Isso é essencial para validação de blocos.

**Como funciona:**
1. Insiro um dado com uma chave
2. Atualizo o mesmo dado (mesma chave, novo valor)
3. Verifico que o valor foi atualizado (não duplicado)
4. Isso prova que a função hash é consistente

### Teste 3: Escalabilidade - Adicionar nó em Sistema Ativo

**O que testa:** A rede pode crescer dinamicamente sem perder dados.

**Por que é importante:** Testa escalabilidade horizontal - um conceito avançado de sistemas distribuídos.

**Conexão com blockchain:** Redes blockchain precisam permitir que novos mineradores/validadores entrem sem interromper operações.

**Como funciona:**
1. Crio 2 nós e insiro 10 dados
2. Adiciono um terceiro nó enquanto o sistema está ativo
3. Verifico que todos os 10 dados ainda estão acessíveis
4. Isso prova que a rede pode escalar sem downtime

### Teste 4: Remoção permanente de dados

**O que testa:** Dados podem ser deletados seletivamente sem afetar outros dados.

**Por que é importante:** Explora a diferença entre sistemas mutáveis (DHT) e imutáveis (blockchain).

**Conexão com blockchain:** Blockchain é imutável - dados não podem ser deletados. DHT permite deleção. Este teste mostra essa diferença fundamental.

**Como funciona:**
1. Insiro 3 dados
2. Deleto apenas 1 dado específico
3. Verifico que o dado deletado não existe mais
4. Verifico que os outros 2 dados não foram afetados

### Teste 5: Inicialização da rede - Primeiro Nó

**O que testa:** A rede precisa de pelo menos um nó para funcionar.

**Por que é importante:** Testa o conceito de "genesis" - o início da rede.

**Conexão com blockchain:** Toda blockchain começa com um bloco genesis (primeiro bloco). Este teste valida o conceito de inicialização.

**Como funciona:**
1. Tento inserir dados em uma DHT vazia (deve falhar)
2. Adiciono o primeiro nó (genesis)
3. Agora a inserção funciona
4. Isso prova que a rede precisa ser inicializada corretamente

## Como Executar

### Executar os Testes

```bash
python test_dht.py
```

Saída esperada:
```
test_1_redistribuicao_apos_remocao_de_no ... ok
test_2_mesmo_dado_em_diferentes_momentos ... ok
test_3_adicionar_no_em_sistema_populado ... ok
test_4_delecao_e_verificacao ... ok
test_5_sistema_vazio_e_primeiro_no ... ok

Ran 5 tests in 0.001s

OK
```

### Usar a DHT no Código

```python
from dht import DHT

# Criar uma nova DHT
dht = DHT()

# Adicionar nós à rede
dht.add_node("node_1")
dht.add_node("node_2")
dht.add_node("node_3")

# Armazenar dados
dht.put("usuario_123", {"nome": "Alice", "saldo": 1000})
dht.put("usuario_456", {"nome": "Bob", "saldo": 500})

# Recuperar dados
dados_alice = dht.get("usuario_123")
print(dados_alice)  # {'nome': 'Alice', 'saldo': 1000}

# Deletar dados
dht.delete("usuario_456")

# Remover um nó (dados serão redistribuídos)
dht.remove_node("node_2")
```

## Aprendizados e Reflexões

### O que Aprendi Implementando DHT

1. **Funções Hash são Fundamentais**
   - Aprendi na prática como SHA-256 distribui dados de forma uniforme
   - Entendi por que blockchain usa funções hash criptográficas
   - Vi como hash determinístico garante consistência

2. **Sistemas Distribuídos são Complexos**
   - Gerenciar múltiplos nós é desafiador
   - Redistribuição de dados precisa ser automática
   - Resiliência requer planejamento cuidadoso

3. **Descentralização Traz Benefícios**
   - Nenhum ponto único de falha
   - Sistema continua funcionando mesmo com falhas parciais
   - Escalabilidade horizontal é possível

4. **Conexão com Smart Contracts**
   - Smart contracts em blockchain precisam acessar dados
   - DHT poderia ser usada para armazenar dados off-chain
   - Combinação de blockchain (imutável) + DHT (mutável) é poderosa

### Aplicações Práticas

Esta implementação de DHT pode ser usada para:

1. **Armazenamento Descentralizado**
   - Similar ao IPFS (InterPlanetary File System)
   - Arquivos distribuídos entre múltiplos nós
   - Resistente à censura

2. **Cache Distribuído**
   - Dados frequentemente acessados distribuídos
   - Reduz carga em servidores centrais
   - Melhora performance

3. **Sistemas de Mensagens P2P**
   - Mensagens roteadas entre peers
   - Sem servidor central
   - Privacidade aumentada

4. **Complemento para Blockchain**
   - Blockchain armazena hashes
   - DHT armazena dados completos
   - Melhor custo-benefício

## Conceitos do Módulo Aplicados

### Matemática: Funções de Dispersão (Hash)

- Implementei SHA-256 para criar identificadores
- Usei módulo (%) para limitar espaço de hash
- Entendi propriedades de distribuição uniforme

### Computação: Protocolos de Consenso

- Hash consistente é uma forma de "consenso" sobre localização de dados
- Todos os nós concordam sobre onde cada dado deve estar
- Similar a como blockchain usa consenso para validar blocos

### Computação: Criptografia

- SHA-256 é uma função hash criptográfica
- Mesma função usada no Bitcoin
- Garante que distribuição de dados é imprevisível

### Negócios: Finanças Descentralizadas (DeFi)

- DHT pode armazenar dados de aplicações DeFi
- Descentralização reduz riscos de censura
- Importante para autonomia financeira

## Estrutura do Projeto

```
ponderada1_DHT/
├── dht.py           # Implementação principal da DHT
├── test_dht.py      # 5 casos de teste
└── README.md        # Esta documentação
```

## Tecnologias Utilizadas

- Python 3.x
- hashlib (SHA-256)
- unittest (testes)

## Diferenciais desta Implementação

1. **Testes Não-Óbvios**
   - Não são apenas CRUD básico
   - Exploram comportamento do sistema
   - Demonstram compreensão profunda

2. **Código Limpo e Comentado**
   - Comentários explicam o "por quê", não apenas o "o quê"
   - Conexões explícitas com blockchain
   - Fácil de entender

3. **Redistribuição Automática**
   - Quando nós entram/saem, dados são redistribuídos
   - Não é trivial de implementar
   - Essencial para resiliência

4. **Documentação Didática**
   - Explica conceitos de forma simples
   - Conecta teoria com prática
   - Mostra aplicações reais

## Limitações e Melhorias Futuras

### Limitações Atuais

1. **Sem Replicação**
   - Cada dado existe em apenas um nó
   - Se o nó falhar antes da redistribuição, dados podem ser perdidos
   - Solução: implementar fator de replicação

2. **Sem Persistência**
   - Dados existem apenas em memória
   - Se todos os nós desligarem, dados são perdidos
   - Solução: adicionar armazenamento em disco

3. **Sem Comunicação de Rede**
   - Implementação é local (um processo)
   - Nós reais estariam em computadores diferentes
   - Solução: adicionar sockets/HTTP para comunicação

### Melhorias Futuras

1. **Adicionar Replicação**
   - Cada dado armazenado em N nós
   - Maior resiliência
   - Tolerância a falhas

2. **Implementar Nós Virtuais**
   - Cada nó físico representa múltiplos nós virtuais
   - Melhor distribuição de carga
   - Usado em sistemas reais como Cassandra

3. **Adicionar Comunicação Real**
   - Nós em processos/máquinas diferentes
   - Protocolo de comunicação (gRPC, HTTP)
   - Sistema verdadeiramente distribuído

4. **Integrar com Blockchain**
   - Armazenar hashes na blockchain
   - Dados completos na DHT
   - Verificação de integridade

## Conclusão

Esta atividade me permitiu entender na prática conceitos fundamentais de sistemas distribuídos que são a base para blockchain e aplicações descentralizadas.

Implementar uma DHT me ajudou a compreender:
- Como funções hash distribuem dados
- Por que descentralização é importante
- Como sistemas P2P funcionam
- A diferença entre sistemas mutáveis e imutáveis

Estes conceitos são essenciais para o desenvolvimento de smart contracts e aplicações descentralizadas que estamos estudando no módulo de blockchain no INTELI.

## Autor

Matheus Henrique Scapolan Silva

Desenvolvido como atividade ponderada do Módulo 5 - Blockchain e Aplicações Descentralizadas - INTELI

## Referências

- Documentação Python hashlib: https://docs.python.org/3/library/hashlib.html
- Consistent Hashing: https://en.wikipedia.org/wiki/Consistent_hashing
- Distributed Hash Tables: https://en.wikipedia.org/wiki/Distributed_hash_table
- Bitcoin e SHA-256: https://en.bitcoin.it/wiki/SHA-256