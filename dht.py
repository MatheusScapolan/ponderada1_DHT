import hashlib
from typing import Optional, Dict, List, Any


class Node:
    """
    Representa um nó individual na rede DHT.
    Similar a um nó em uma rede blockchain peer-to-peer.
    """
    
    def __init__(self, node_id: str):
        self.node_id = node_id
        self.data = {}
        self.hash_value = self._calculate_hash(node_id)
    
    def _calculate_hash(self, value: str) -> int:
        """
        Calcula hash SHA-256 do valor.
        Mesmo conceito usado em blockchain para criar identificadores únicos.
        """
        hash_bytes = hashlib.sha256(value.encode()).hexdigest()
        return int(hash_bytes, 16) % (2**16)
    
    def store(self, key: str, value: Any) -> bool:
        """Armazena um par chave-valor no nó"""
        self.data[key] = value
        return True
    
    def retrieve(self, key: str) -> Optional[Any]:
        """Recupera um valor pela chave"""
        return self.data.get(key)
    
    def remove(self, key: str) -> bool:
        """Remove uma chave do nó"""
        if key in self.data:
            del self.data[key]
            return True
        return False
    
    def get_all_keys(self) -> List[str]:
        """Retorna todas as chaves armazenadas neste nó"""
        return list(self.data.keys())


class DHT:
    """
    Distributed Hash Table - Sistema de armazenamento distribuído.
    Conceito fundamental para entender redes blockchain descentralizadas.
    """

    def __init__(self):
        self.nodes: Dict[str, Node] = {}
        self.ring: List[tuple] = []

    def _hash_key(self, key: str) -> int:
        """
        Função de dispersão (hash) para determinar posição no anel.
        Fundamental em blockchain para criar endereços e identificadores.
        """
        hash_bytes = hashlib.sha256(key.encode()).hexdigest()
        return int(hash_bytes, 16) % (2**16)

    def add_node(self, node_id: str) -> bool:
        """
        Adiciona um novo nó à rede DHT.
        Similar a um novo peer entrando na rede blockchain.
        """
        if node_id in self.nodes:
            return False

        # Coleta todos os dados existentes antes de adicionar o nó
        all_data = {}
        for existing_node in self.nodes.values():
            all_data.update(existing_node.data.copy())

        # Cria e adiciona o novo nó
        node = Node(node_id)
        self.nodes[node_id] = node
        self.ring.append((node.hash_value, node_id))
        self.ring.sort()

        # Redistribui todos os dados
        # Limpa os nós existentes
        for existing_node in self.nodes.values():
            existing_node.data.clear()

        # Re-insere todos os dados (agora serão redistribuídos)
        for key, value in all_data.items():
            self.put(key, value)

        return True

    def remove_node(self, node_id: str) -> bool:
        """
        Remove um nó da rede e redistribui seus dados.
        Simula um peer saindo da rede.
        """
        if node_id not in self.nodes:
            return False

        node = self.nodes[node_id]
        node_hash = node.hash_value

        # Pega todos os dados do nó que será removido
        data_to_redistribute = node.data.copy()

        # Remove o nó
        del self.nodes[node_id]
        self.ring = [(h, nid) for h, nid in self.ring if nid != node_id]

        # Redistribui os dados
        for key, value in data_to_redistribute.items():
            self.put(key, value)

        return True

    def _find_responsible_node(self, key: str) -> Optional[str]:
        """
        Encontra o nó responsável por armazenar uma chave.
        Usa hash consistente - conceito importante em sistemas distribuídos.
        """
        if not self.ring:
            return None

        key_hash = self._hash_key(key)

        # Busca o primeiro nó com hash >= key_hash
        for node_hash, node_id in self.ring:
            if node_hash >= key_hash:
                return node_id

        # Se não encontrou, usa o primeiro nó (anel circular)
        return self.ring[0][1]

    def put(self, key: str, value: Any) -> bool:
        """
        Armazena um par chave-valor na DHT.
        Similar a adicionar uma transação em blockchain.
        """
        node_id = self._find_responsible_node(key)
        if not node_id:
            return False

        return self.nodes[node_id].store(key, value)

    def get(self, key: str) -> Optional[Any]:
        """
        Recupera um valor da DHT.
        Similar a consultar dados na blockchain.
        """
        node_id = self._find_responsible_node(key)
        if not node_id:
            return None

        return self.nodes[node_id].retrieve(key)

    def delete(self, key: str) -> bool:
        """Remove uma chave da DHT"""
        node_id = self._find_responsible_node(key)
        if not node_id:
            return False

        return self.nodes[node_id].remove(key)

