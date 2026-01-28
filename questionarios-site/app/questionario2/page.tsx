"use client";

import { useState } from "react";
import Link from "next/link";

type Questao = {
  id: string;
  texto: string;
  categoria: string;
  pontos: number;
};

const questoes: Questao[] = [
  // CONSTITUCIONAL
  { id: "c1", texto: "Fraqueza física significativa ou fadiga nas atividades do dia a dia", categoria: "Constitucional", pontos: 1 },
  { id: "c2", texto: "Crises de fadiga extrema", categoria: "Constitucional", pontos: 1 },
  { id: "c3", texto: "Perda de peso apesar de manter dieta habitual", categoria: "Constitucional", pontos: 1 },
  
  // AGRAVANTES
  { id: "ag1", texto: "Privação de sono (acordado por mais de 24 horas)", categoria: "Agravantes", pontos: 1 },
  { id: "ag2", texto: "Fome ou jejum (sem comida o dia todo)", categoria: "Agravantes", pontos: 1 },
  { id: "ag3", texto: "Alimentos ricos em histamina", categoria: "Agravantes", pontos: 1 },
  { id: "ag4", texto: "Consumo de álcool", categoria: "Agravantes", pontos: 0 },
  { id: "ag5", texto: "Esforço físico", categoria: "Agravantes", pontos: 0 },
  { id: "ag6", texto: "Calor", categoria: "Agravantes", pontos: 0 },
  { id: "ag7", texto: "Frio", categoria: "Agravantes", pontos: 0 },
  { id: "ag8", texto: "Estresse", categoria: "Agravantes", pontos: 0 },
  
  // OLHOS/OUVIDOS/NARIZ/BOCA (pontue 1 se um ou mais presente)
  { id: "oonb", texto: "Zumbidos nos ouvidos, nariz entupido/escorrendo, ou olhos secos/vermelhos", categoria: "Olhos/Ouvidos/Nariz/Boca", pontos: 1 },
  
  // TÓRAX E CORAÇÃO
  { id: "tc1", texto: "Dor em ardência/pressão no peito (exames cardíacos normais)", categoria: "Tórax e Coração", pontos: 1 },
  { id: "tc2", texto: "Frequência cardíaca rápida (palpitações)", categoria: "Tórax e Coração", pontos: 1 },
  { id: "tc3", texto: "Vermelhidão ou rubor da pele (rosto/corpo superior)", categoria: "Tórax e Coração", pontos: 2 },
  { id: "tc4", texto: "Calorões (duram 2-5 min, com náuseas)", categoria: "Tórax e Coração", pontos: 2 },
  { id: "tc5", texto: "Tonturas súbitas com desmaio ou quase", categoria: "Tórax e Coração", pontos: 0 },
  { id: "tc6", texto: "Aumento temporário súbito da pressão arterial", categoria: "Tórax e Coração", pontos: 0 },
  
  // PULMÕES (pontue 1 se um ou mais presente)
  { id: "pul", texto: "Tosse seca, falta de ar, ou chiado no peito (tipo asma)", categoria: "Pulmões", pontos: 1 },
  
  // ABDÔMEN
  { id: "ab1", texto: "Náuseas (com ou sem vômitos)", categoria: "Abdômen", pontos: 1 },
  { id: "ab2", texto: "Dor no abdômen", categoria: "Abdômen", pontos: 1 },
  { id: "ab3", texto: "Dor em ardência", categoria: "Abdômen", pontos: 1 },
  { id: "ab4", texto: "Dor em cólicas ou espástica", categoria: "Abdômen", pontos: 1 },
  { id: "ab5", texto: "Dor associa-se a diarreia", categoria: "Abdômen", pontos: 1 },
  { id: "ab6", texto: "Crises de inchaço/distensão visível em minutos", categoria: "Abdômen", pontos: 1 },
  
  // URINA/PELVE
  { id: "up1", texto: "Dor na bexiga/pelve com micção frequente/urgente (culturas normais)", categoria: "Urina/Pelve", pontos: 1 },
  
  // NEUROLÓGICO
  { id: "neu1", texto: "Dores de cabeça (enxaqueca)", categoria: "Neurológico", pontos: 1 },
  { id: "neu2", texto: "Nevoeiro mental (dificuldade concentração/palavras)", categoria: "Neurológico", pontos: 1 },
  { id: "neu3", texto: "Neuropatia (dor/formigamento pernas/braços)", categoria: "Neurológico", pontos: 1 },
  
  // PELE
  { id: "pe1", texto: "Urticária (manchas vermelhas elevadas com coceira)", categoria: "Pele", pontos: 1 },
  { id: "pe2", texto: "Coceira com ou sem alterações da pele", categoria: "Pele", pontos: 0 },
  { id: "pe3", texto: "Lesões com coceira tipo acne", categoria: "Pele", pontos: 1 },
  { id: "pe4", texto: "Coceira ao redor do ânus durante crises", categoria: "Pele", pontos: 1 },
  { id: "pe5", texto: "Inchaço indolor (lábios/bochechas/pálpebras)", categoria: "Pele", pontos: 1 },
  { id: "pe6", texto: "Manchas marrom-avermelhadas ou nódulos sob a pele", categoria: "Pele", pontos: 2 },
  { id: "pe7", texto: "Hemangiomas", categoria: "Pele", pontos: 1 },
  
  // HEMATOLÓGICO (pontue 1 se um ou ambos presentes)
  { id: "hem", texto: "Hematomas fáceis, sangramentos nasais, ou sangramento menstrual aumentado", categoria: "Hematológico", pontos: 1 },
  
  // OSSO (pontue 1 se um ou ambos presentes)
  { id: "oss", texto: "Dor óssea múltipla e/ou osteoporose sem causa conhecida", categoria: "Osso", pontos: 1 },
  
  // PERGUNTAS GERAIS
  { id: "pg1", texto: "Resfriados que evoluem para infecções bacterianas", categoria: "Perguntas Gerais", pontos: 1 },
  { id: "pg2", texto: "Doença episódica (vem em crises)", categoria: "Perguntas Gerais", pontos: 1 },
  { id: "pg3", texto: "Períodos sem sintomas encurtaram", categoria: "Perguntas Gerais", pontos: 1 },
  { id: "pg4", texto: "Anti-histamínicos aliviam náuseas", categoria: "Perguntas Gerais", pontos: 1 },
];

export default function Questionario2() {
  const [respostas, setRespostas] = useState<Record<string, boolean>>({});

  const handleChange = (id: string, checked: boolean) => {
    setRespostas(prev => ({ ...prev, [id]: checked }));
  };

  const calcularPontuacao = () => {
    let pontuacaoTotal = 0;
    Object.entries(respostas).forEach(([id, marcado]) => {
      if (marcado) {
        const questao = questoes.find(q => q.id === id);
        if (questao) {
          pontuacaoTotal += questao.pontos;
        }
      }
    });
    return pontuacaoTotal;
  };

  const pontuacao = calcularPontuacao();
  const marcados = Object.values(respostas).filter(Boolean).length;
  
  const interpretacao = () => {
    if (pontuacao < 9) {
      return {
        titulo: "Pontuação Baixa",
        texto: "A pontuação não sugere fortemente ativação patológica de mastócitos. Consulte seu médico para avaliação adequada.",
        cor: "bg-gray-100 border-gray-400 text-gray-800"
      };
    } else if (pontuacao >= 9 && pontuacao <= 13) {
      return {
        titulo: "Pontuação Moderada",
        texto: "Ativação patológica de mastócitos como causa da queixa é ASSUMIDA. Consulte um especialista para avaliação detalhada.",
        cor: "bg-yellow-100 border-yellow-500 text-yellow-900"
      };
    } else {
      return {
        titulo: "Pontuação Alta",
        texto: "Diagnóstico de síndrome de liberação de mediadores dos mastócitos é CLINICAMENTE CONFIRMADO. Procure um especialista urgentemente.",
        cor: "bg-red-100 border-red-500 text-red-900"
      };
    }
  };

  const resultado = interpretacao();
  const categorias = [...new Set(questoes.map(q => q.categoria))];

  return (
    <div className="min-h-screen bg-gradient-to-br from-indigo-50 to-purple-100 py-8 px-4">
      <div className="max-w-5xl mx-auto">
        <div className="mb-6">
          <Link href="/" className="text-indigo-600 hover:text-indigo-800 flex items-center">
            <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
            </svg>
            Voltar
          </Link>
        </div>

        <header className="bg-white rounded-lg shadow-lg p-6 mb-8">
          <h1 className="text-3xl font-bold text-gray-800 mb-2">
            Síndrome de Liberação de Mediadores dos Mastócitos
          </h1>
          <p className="text-gray-600">
            Questionário diagnóstico com sistema de pontuação
          </p>
        </header>

        <div className="bg-white rounded-lg shadow-lg p-6 mb-6">
          <div className="grid grid-cols-2 md:grid-cols-3 gap-4 text-center">
            <div className="bg-indigo-50 p-4 rounded">
              <div className="text-4xl font-bold text-indigo-600">{pontuacao}</div>
              <div className="text-sm text-gray-600">Pontuação Total</div>
            </div>
            <div className="bg-purple-50 p-4 rounded">
              <div className="text-4xl font-bold text-purple-600">{marcados}</div>
              <div className="text-sm text-gray-600">Itens Marcados</div>
            </div>
            <div className={`${resultado.cor} p-4 rounded border-2 col-span-2 md:col-span-1`}>
              <div className="text-lg font-bold">{resultado.titulo}</div>
              <div className="text-xs mt-1">Interpretação</div>
            </div>
          </div>
        </div>

        {categorias.map(categoria => (
          <div key={categoria} className="bg-white rounded-lg shadow-lg p-6 mb-6">
            <h2 className="text-xl font-bold text-gray-800 mb-4 pb-2 border-b-2 border-indigo-500">
              {categoria}
            </h2>
            
            <div className="space-y-3">
              {questoes.filter(q => q.categoria === categoria).map(questao => (
                <div key={questao.id} className="flex items-start gap-4 p-3 hover:bg-gray-50 rounded">
                  <input
                    type="checkbox"
                    id={questao.id}
                    checked={respostas[questao.id] || false}
                    onChange={(e) => handleChange(questao.id, e.target.checked)}
                    className="mt-1 w-5 h-5 text-indigo-600 rounded focus:ring-2 focus:ring-indigo-500"
                  />
                  <label htmlFor={questao.id} className="flex-1 text-gray-700 cursor-pointer">
                    {questao.texto}
                  </label>
                  <span className="text-sm font-bold text-indigo-600 bg-indigo-50 px-3 py-1 rounded">
                    {questao.pontos} {questao.pontos === 1 ? 'ponto' : 'pontos'}
                  </span>
                </div>
              ))}
            </div>
          </div>
        ))}

        <div className="bg-white rounded-lg shadow-lg p-8">
          <h3 className="text-2xl font-bold text-gray-800 mb-4">Resultado do Questionário</h3>
          
          <div className="space-y-4">
            <div className="flex justify-between items-center text-xl">
              <span className="font-semibold">Pontuação Total:</span>
              <span className="text-3xl font-bold text-indigo-600">{pontuacao} pontos</span>
            </div>
            
            <div className={`p-6 ${resultado.cor} rounded-lg border-2`}>
              <h4 className="text-xl font-bold mb-2">{resultado.titulo}</h4>
              <p className="text-base">{resultado.texto}</p>
            </div>

            <div className="bg-blue-50 p-4 rounded-lg border-l-4 border-blue-500">
              <h5 className="font-bold mb-2">Interpretação da Pontuação:</h5>
              <ul className="space-y-1 text-sm">
                <li>• <strong>0-8 pontos:</strong> Pontuação baixa</li>
                <li>• <strong>9-13 pontos:</strong> Ativação patológica de mastócitos assumida</li>
                <li>• <strong>14+ pontos:</strong> Diagnóstico clinicamente confirmado</li>
              </ul>
            </div>

            <div className="mt-6 p-4 bg-yellow-50 border-l-4 border-yellow-400 rounded">
              <p className="text-sm text-yellow-800">
                <strong>Aviso Importante:</strong> Este questionário é uma ferramenta de triagem clínica. Os resultados devem ser interpretados por um médico especialista. Não substitui consulta médica profissional.
              </p>
            </div>

            <button
              onClick={() => window.print()}
              className="mt-6 w-full bg-indigo-600 text-white py-3 px-6 rounded-lg font-semibold hover:bg-indigo-700 transition"
            >
              Imprimir Resultados
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}
