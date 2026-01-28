"use client";

import { useState } from "react";
import Link from "next/link";

type Sintoma = {
  id: string;
  texto: string;
  categoria: string;
};

const sintomas: Sintoma[] = [
  // SAÚDE GERAL
  { id: "sg1", texto: "Fraqueza física significativa ou fadiga nas atividades do dia a dia", categoria: "Saúde Geral" },
  { id: "sg2", texto: "Crises de fadiga extrema, pode ser difícil manter os olhos abertos", categoria: "Saúde Geral" },
  { id: "sg3", texto: "Às vezes perco peso apesar de manter minha dieta habitual", categoria: "Saúde Geral" },
  
  // OLHOS, OUVIDOS, NARIZ, BOCA
  { id: "oonb1", texto: "Zumbidos ou sons estranhos nos ouvidos", categoria: "Olhos, Ouvidos, Nariz e Boca" },
  { id: "oonb2", texto: "Olhos secos, com coceira, vermelhos, ardência ou sensação de areia", categoria: "Olhos, Ouvidos, Nariz e Boca" },
  { id: "oonb3", texto: "Nariz entupido ou escorrendo", categoria: "Olhos, Ouvidos, Nariz e Boca" },
  { id: "oonb4", texto: "Inflamação ou úlceras da boca", categoria: "Olhos, Ouvidos, Nariz e Boca" },
  
  // TÓRAX E CORAÇÃO
  { id: "tc1", texto: "Ardência e/ou dor em pressão no peito", categoria: "Tórax e Coração" },
  { id: "tc2", texto: "Frequência cardíaca rápida (palpitações)", categoria: "Tórax e Coração" },
  { id: "tc3", texto: "Vermelhidão ou rubor da pele, especialmente rosto ou parte superior do corpo", categoria: "Tórax e Coração" },
  { id: "tc4", texto: "Calorões (geralmente com pele seca, duram 2 a 5 minutos)", categoria: "Tórax e Coração" },
  { id: "tc5", texto: "Tonturas súbitas/sensação de desmaio com desmaio ou quase", categoria: "Tórax e Coração" },
  
  // PULMÕES
  { id: "p1", texto: "Tosse seca irritativa ou necessidade de tossir", categoria: "Pulmões" },
  { id: "p2", texto: "Sensação de falta de ar ou dificuldade para encher os pulmões", categoria: "Pulmões" },
  { id: "p3", texto: "Queixas tipo asma (chiado no peito)", categoria: "Pulmões" },
  
  // ABDÔMEN
  { id: "a1", texto: "Crises de inchaço ou distensão visível em minutos", categoria: "Abdômen" },
  { id: "a2", texto: "Dor no abdômen", categoria: "Abdômen" },
  { id: "a3", texto: "A dor é em ardência", categoria: "Abdômen" },
  { id: "a4", texto: "A dor é em cólicas ou espástica", categoria: "Abdômen" },
  { id: "a5", texto: "A dor associa-se a diarreia (fezes líquidas ou moles)", categoria: "Abdômen" },
  { id: "a6", texto: "Náuseas (com ou sem vômitos)", categoria: "Abdômen" },
  
  // NEUROLÓGICO
  { id: "n1", texto: "Dores de cabeça tipo enxaqueca (latejante só de um lado)", categoria: "Neurológico" },
  { id: "n2", texto: "Nevoeiro mental – dificuldade para encontrar palavras e/ou concentração", categoria: "Neurológico" },
  { id: "n3", texto: "Neuropatia: dor nas pernas ou braços e/ou sensações alteradas", categoria: "Neurológico" },
  { id: "n4", texto: "Dor muscular e/ou articular crônica e sensibilidade", categoria: "Neurológico" },
  
  // PELE
  { id: "pe1", texto: "Urticária (manchas vermelhas elevadas com coceira)", categoria: "Pele" },
  { id: "pe2", texto: "Hemangiomas (manchas vermelhas brilhantes elevadas ou planas)", categoria: "Pele" },
  { id: "pe3", texto: "Lesões na pele com coceira que parecem acne", categoria: "Pele" },
  { id: "pe4", texto: "Nódulos sob a pele", categoria: "Pele" },
  { id: "pe5", texto: "Inchaço indolor, sem coceira (especialmente lábios, bochechas, pálpebras)", categoria: "Pele" },
  { id: "pe6", texto: "Coceira na área ao redor do ânus durante as crises", categoria: "Pele" },
  { id: "pe7", texto: "Queda de cabelo súbita e significativa", categoria: "Pele" },
  
  // HEMATOLÓGICO
  { id: "h1", texto: "Hematomas após pequenos traumatismos", categoria: "Hematológico" },
  { id: "h2", texto: "Sangramentos nasais incomuns", categoria: "Hematológico" },
  { id: "h3", texto: "Apenas mulheres: sangramento menstrual significativo", categoria: "Hematológico" },
  
  // OSSO
  { id: "o1", texto: "Dor óssea que geralmente ocorre em mais de um osso", categoria: "Osso" },
  { id: "o2", texto: "A densitometria óssea mostrou osteoporose ou osteopenia sem causa conhecida", categoria: "Osso" },
];

export default function Questionario1() {
  const [respostas, setRespostas] = useState<Record<string, { aplica: boolean; intensidade: number }>>({});
  const [mostrarResultado, setMostrarResultado] = useState(false);

  const handleAplicaChange = (id: string, aplica: boolean) => {
    setRespostas(prev => ({
      ...prev,
      [id]: { aplica, intensidade: aplica ? (prev[id]?.intensidade || 5) : 0 }
    }));
  };

  const handleIntensidadeChange = (id: string, intensidade: number) => {
    setRespostas(prev => ({
      ...prev,
      [id]: { ...(prev[id] || { aplica: true }), intensidade }
    }));
  };

  const calcularResultado = () => {
    const sintomasAplicados = Object.values(respostas).filter(r => r.aplica).length;
    const intensidadeTotal = Object.values(respostas).reduce((sum, r) => sum + (r.aplica ? r.intensidade : 0), 0);
    const intensidadeMedia = sintomasAplicados > 0 ? (intensidadeTotal / sintomasAplicados).toFixed(1) : "0";
    
    return {
      total: sintomas.length,
      aplicados: sintomasAplicados,
      intensidadeTotal,
      intensidadeMedia,
      percentual: ((sintomasAplicados / sintomas.length) * 100).toFixed(0)
    };
  };

  const resultado = calcularResultado();
  
  // Agrupar sintomas por categoria
  const categorias = [...new Set(sintomas.map(s => s.categoria))];

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-8 px-4">
      <div className="max-w-5xl mx-auto">
        <div className="mb-6">
          <Link href="/" className="text-blue-600 hover:text-blue-800 flex items-center">
            <svg className="w-5 h-5 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M15 19l-7-7 7-7" />
            </svg>
            Voltar
          </Link>
        </div>

        <header className="bg-white rounded-lg shadow-lg p-6 mb-8">
          <h1 className="text-3xl font-bold text-gray-800 mb-2">
            Questionário de Ativação de Mastócitos
          </h1>
          <p className="text-gray-600">
            Marque os sintomas que se aplicam a você e indique a intensidade (1 = muito leve, 10 = insuportável)
          </p>
        </header>

        <div className="bg-white rounded-lg shadow-lg p-6 mb-6">
          <div className="grid grid-cols-2 md:grid-cols-4 gap-4 text-center">
            <div className="bg-blue-50 p-4 rounded">
              <div className="text-3xl font-bold text-blue-600">{resultado.aplicados}</div>
              <div className="text-sm text-gray-600">Sintomas marcados</div>
            </div>
            <div className="bg-indigo-50 p-4 rounded">
              <div className="text-3xl font-bold text-indigo-600">{resultado.percentual}%</div>
              <div className="text-sm text-gray-600">Do total</div>
            </div>
            <div className="bg-purple-50 p-4 rounded">
              <div className="text-3xl font-bold text-purple-600">{resultado.intensidadeTotal}</div>
              <div className="text-sm text-gray-600">Intensidade total</div>
            </div>
            <div className="bg-pink-50 p-4 rounded">
              <div className="text-3xl font-bold text-pink-600">{resultado.intensidadeMedia}</div>
              <div className="text-sm text-gray-600">Intensidade média</div>
            </div>
          </div>
        </div>

        {categorias.map(categoria => (
          <div key={categoria} className="bg-white rounded-lg shadow-lg p-6 mb-6">
            <h2 className="text-xl font-bold text-gray-800 mb-4 pb-2 border-b-2 border-blue-500">
              {categoria}
            </h2>
            
            <div className="space-y-4">
              {sintomas.filter(s => s.categoria === categoria).map(sintoma => (
                <div key={sintoma.id} className="flex items-start gap-4 p-3 hover:bg-gray-50 rounded">
                  <input
                    type="checkbox"
                    id={sintoma.id}
                    checked={respostas[sintoma.id]?.aplica || false}
                    onChange={(e) => handleAplicaChange(sintoma.id, e.target.checked)}
                    className="mt-1 w-5 h-5 text-blue-600 rounded focus:ring-2 focus:ring-blue-500"
                  />
                  <label htmlFor={sintoma.id} className="flex-1 text-gray-700 cursor-pointer">
                    {sintoma.texto}
                  </label>
                  {respostas[sintoma.id]?.aplica && (
                    <div className="flex items-center gap-2">
                      <input
                        type="range"
                        min="1"
                        max="10"
                        value={respostas[sintoma.id]?.intensidade || 5}
                        onChange={(e) => handleIntensidadeChange(sintoma.id, parseInt(e.target.value))}
                        className="w-32"
                      />
                      <span className="text-lg font-bold text-blue-600 w-8">
                        {respostas[sintoma.id]?.intensidade}
                      </span>
                    </div>
                  )}
                </div>
              ))}
            </div>
          </div>
        ))}

        <div className="bg-white rounded-lg shadow-lg p-8">
          <h3 className="text-2xl font-bold text-gray-800 mb-4">Resumo do Questionário</h3>
          <div className="space-y-3 text-lg">
            <p><strong>Total de sintomas avaliados:</strong> {resultado.total}</p>
            <p><strong>Sintomas que se aplicam:</strong> {resultado.aplicados} ({resultado.percentual}%)</p>
            <p><strong>Intensidade total:</strong> {resultado.intensidadeTotal}</p>
            <p><strong>Intensidade média:</strong> {resultado.intensidadeMedia}</p>
          </div>
          
          <div className="mt-6 p-4 bg-yellow-50 border-l-4 border-yellow-400 rounded">
            <p className="text-sm text-yellow-800">
              <strong>Importante:</strong> Este resultado é apenas informativo. Leve este questionário preenchido ao seu médico para avaliação adequada.
            </p>
          </div>

          <button
            onClick={() => window.print()}
            className="mt-6 w-full bg-blue-600 text-white py-3 px-6 rounded-lg font-semibold hover:bg-blue-700 transition"
          >
            Imprimir Resultados
          </button>
        </div>
      </div>
    </div>
  );
}
