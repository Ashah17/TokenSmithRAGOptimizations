#OPTIMIZATION 1 - hierarchical chat memory module 

from collections import deque, defaultdict

class ChatMemory:
    def __init__(self, window_size = 5):

        self.window_size = window_size
        self.num_items = 1
        self.memory = deque(maxlen = window_size) #sliding window of previous 5 conversations
        self.long_term_memory = defaultdict() #enumerated representation of all conversations
        
    def dump(self, question, ans):
        # dump current user question and LLM answer into sliding window memory and long term memory
        
        memory_text = f"The previous user question was: {question} \n The LLM answer to that previous user question was: {ans}"
        self.memory.append(memory_text)
        self.long_term_memory[self.num_items] = memory_text
        self.num_items += 1
    
    def retrieve(self):
        # retrieve n-entries from the sliding window memory

        str_memory = ""
        str_memory = str_memory.join(self.memory)
        return str_memory
    
    def retrieve_full(self):
        # retrieve the entire conversation memory so far 

        str_memory_full = []
        for k in self.long_term_memory:
            memory_text = f"The number {k} user question and LLM answer was: \n {self.long_term_memory[k]}"
            str_memory_full.append(memory_text)
        
        return str_memory_full
    
    def clear(self):
        # clear both memories

        self.memory.clear()
        self.long_term_memory.clear()
        self.num_items = 0
    