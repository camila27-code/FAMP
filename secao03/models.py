from typing import Optional

from pydantic import BaseModel, validator


class curso(BaseModel):
    id: Optional[int] = None
    titulo: str
    aulas: int # mais de 12
    horas: int # mais de 10

    @validator('titulo')
    def validar_titulo(cls, value): 
        # validacao 1
        palavras = value.split(' ')
        if len(palavras) < 3:
            raise ValueError('O titulo deve ter pelo menoa 3 palavras')
        # validacao 2
        if value.islower():
            raise ValueError('O titulo deve ser capitalizado.')
        
        return value
    
cursos = [
    curso(id=1, titulo='Programação para Leigos', aulas=42, horas=56),
    curso(id=2, titulo='Algoritimos e Lógica de programação', aulas=52, horas=66), 
]
