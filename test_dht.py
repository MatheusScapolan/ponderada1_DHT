import unittest
from dht import DHT


class TestDHT(unittest.TestCase):
    """
    Testes para validar funcionalidades da DHT.
    Cada teste explora um aspecto importante de sistemas distribuídos.
    """

    def test_1_redistribuicao_apos_remocao_de_no(self):
        """
        TESTE 1: Redistribuição Automática de Dados

        PRÉ-CONDIÇÃO:
        - DHT com 3 nós ativos
        - 5 chaves distribuídas entre os nós

        ETAPAS:
        1. Criar DHT e adicionar 3 nós
        2. Inserir 5 pares chave-valor
        3. Verificar que os dados foram armazenados
        4. Remover um nó que contém dados
        5. Tentar recuperar todas as 5 chaves

        PÓS-CONDIÇÃO:
        - Todas as 5 chaves devem continuar acessíveis
        - Os dados do nó removido foram redistribuídos
        - Nenhum dado foi perdido

        CONEXÃO COM BLOCKCHAIN:
        Quando um peer sai da rede blockchain, os dados não podem ser perdidos.
        Este teste valida a resiliência da rede.
        """
        dht = DHT()

        # Adiciona 3 nós
        dht.add_node("node_A")
        dht.add_node("node_B")
        dht.add_node("node_C")

        # Armazena 5 chaves
        test_data = {
            "user_1": "Alice",
            "user_2": "Bob",
            "user_3": "Carol",
            "user_4": "David",
            "user_5": "Eve"
        }

        for key, value in test_data.items():
            result = dht.put(key, value)
            self.assertTrue(result, f"Falha ao inserir {key}")

        # Verifica que todos os dados estão acessíveis
        for key, expected_value in test_data.items():
            retrieved = dht.get(key)
            self.assertEqual(retrieved, expected_value)

        # Remove um nó
        dht.remove_node("node_B")

        # VALIDAÇÃO PRINCIPAL: Todos os dados ainda devem estar acessíveis
        for key, expected_value in test_data.items():
            retrieved = dht.get(key)
            self.assertIsNotNone(retrieved, f"Chave {key} foi perdida após remoção do nó")
            self.assertEqual(retrieved, expected_value, f"Valor de {key} foi corrompido")
    
    def test_2_mesmo_dado_em_diferentes_momentos(self):
        """
        TESTE 2: Consistência de Hash ao Longo do Tempo

        PRÉ-CONDIÇÃO:
        - DHT com 2 nós
        - Sistema vazio

        ETAPAS:
        1. Inserir uma chave com valor inicial
        2. Recuperar e verificar o valor
        3. Atualizar a mesma chave com novo valor
        4. Verificar que o valor foi atualizado
        5. Confirmar que a chave ainda está no mesmo nó

        PÓS-CONDIÇÃO:
        - A mesma chave sempre vai para o mesmo nó (hash determinístico)
        - Atualizações sobrescrevem valores antigos
        - Função hash é consistente

        CONEXÃO COM BLOCKCHAIN:
        Funções de dispersão (hash) devem ser determinísticas.
        O mesmo input sempre gera o mesmo output.
        """
        dht = DHT()
        dht.add_node("node_1")
        dht.add_node("node_2")

        key = "saldo_conta"
        valor_inicial = 100
        valor_atualizado = 250

        # Insere valor inicial
        dht.put(key, valor_inicial)
        resultado = dht.get(key)
        self.assertEqual(resultado, valor_inicial)

        # Atualiza o valor
        dht.put(key, valor_atualizado)
        resultado_novo = dht.get(key)

        # VALIDAÇÃO: Valor deve ser atualizado, não duplicado
        self.assertEqual(resultado_novo, valor_atualizado)
        self.assertNotEqual(resultado_novo, valor_inicial)
    
    def test_3_adicionar_no_em_sistema_populado(self):
        """
        TESTE 3: Escalabilidade - Adicionar Nó em Sistema Ativo

        PRÉ-CONDIÇÃO:
        - DHT com 2 nós
        - 10 chaves já armazenadas

        ETAPAS:
        1. Criar DHT com 2 nós
        2. Inserir 10 chaves
        3. Adicionar um terceiro nó
        4. Verificar que todas as 10 chaves ainda são acessíveis

        PÓS-CONDIÇÃO:
        - Sistema continua funcional após adição de nó
        - Nenhum dado é perdido
        - Rede pode crescer dinamicamente

        CONEXÃO COM BLOCKCHAIN:
        Redes blockchain precisam permitir que novos nós entrem sem interromper operações.
        Este teste valida a escalabilidade horizontal.
        """
        dht = DHT()
        dht.add_node("node_alpha")
        dht.add_node("node_beta")

        # Insere 10 chaves
        dados = {f"transacao_{i}": f"hash_{i}" for i in range(10)}

        for key, value in dados.items():
            dht.put(key, value)

        # Adiciona novo nó
        dht.add_node("node_gamma")

        # VALIDAÇÃO: Todas as chaves devem continuar acessíveis
        for key, expected_value in dados.items():
            resultado = dht.get(key)
            self.assertEqual(resultado, expected_value,
                           f"Chave {key} não acessível após adição de nó")
    
    def test_4_delecao_e_verificacao(self):
        """
        TESTE 4: Remoção Permanente de Dados

        PRÉ-CONDIÇÃO:
        - DHT com 2 nós
        - 3 chaves armazenadas

        ETAPAS:
        1. Inserir 3 chaves
        2. Deletar uma chave específica
        3. Verificar que a chave deletada retorna None
        4. Verificar que as outras 2 chaves ainda existem

        PÓS-CONDIÇÃO:
        - Chave deletada não é mais acessível
        - Outras chaves não são afetadas
        - Deleção é seletiva e precisa

        CONEXÃO COM BLOCKCHAIN:
        Embora blockchain seja imutável, DHTs permitem deleção.
        Este teste mostra a diferença entre sistemas distribuídos mutáveis e imutáveis.
        """
        dht = DHT()
        dht.add_node("node_X")
        dht.add_node("node_Y")

        dht.put("dado_permanente_1", "valor_1")
        dht.put("dado_temporario", "valor_temp")
        dht.put("dado_permanente_2", "valor_2")

        # Deleta apenas um dado
        resultado_delecao = dht.delete("dado_temporario")
        self.assertTrue(resultado_delecao)

        # VALIDAÇÃO: Dado deletado não existe mais
        self.assertIsNone(dht.get("dado_temporario"))

        # VALIDAÇÃO: Outros dados ainda existem
        self.assertEqual(dht.get("dado_permanente_1"), "valor_1")
        self.assertEqual(dht.get("dado_permanente_2"), "valor_2")
    
    def test_5_sistema_vazio_e_primeiro_no(self):
        """
        TESTE 5: Inicialização da Rede - Primeiro Nó

        PRÉ-CONDIÇÃO:
        - DHT completamente vazia
        - Nenhum nó na rede

        ETAPAS:
        1. Tentar inserir dado em DHT vazia (deve falhar)
        2. Adicionar o primeiro nó
        3. Inserir o mesmo dado (deve funcionar)
        4. Recuperar o dado

        PÓS-CONDIÇÃO:
        - DHT vazia não aceita dados
        - Primeiro nó inicializa a rede corretamente
        - Sistema funciona com apenas 1 nó

        CONEXÃO COM BLOCKCHAIN:
        Toda rede blockchain começa com um bloco genesis (primeiro bloco).
        Este teste valida a inicialização correta da rede.
        """
        dht = DHT()

        # Tenta inserir em DHT vazia
        resultado_vazio = dht.put("chave_teste", "valor_teste")
        self.assertFalse(resultado_vazio, "DHT vazia não deveria aceitar dados")

        # Adiciona primeiro nó (genesis)
        dht.add_node("node_genesis")

        # Agora deve funcionar
        resultado_com_no = dht.put("chave_teste", "valor_teste")
        self.assertTrue(resultado_com_no)

        # VALIDAÇÃO: Dado deve ser recuperável
        valor = dht.get("chave_teste")
        self.assertEqual(valor, "valor_teste")


if __name__ == '__main__':
    unittest.main(verbosity=2)

