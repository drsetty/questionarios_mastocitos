"use client";

import Link from "next/link";

export default function Home() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4">
      <div className="max-w-4xl mx-auto">
        <header className="text-center mb-12">
          <h1 className="text-4xl font-bold text-gray-800 mb-4">
            Questionários de Ativação de Mastócitos
          </h1>
          <p className="text-lg text-gray-600">
            Avaliação clínica para síndromes relacionadas a mastócitos
          </p>
        </header>

        <div className="grid md:grid-cols-2 gap-6">
          {/* Questionário 1 */}
          <Link href="/questionario1">
            <div className="bg-white rounded-lg shadow-lg p-8 hover:shadow-xl transition-shadow cursor-pointer border-2 border-transparent hover:border-blue-500">
              <div className="w-16 h-16 bg-blue-500 rounded-full flex items-center justify-center mb-4">
                <span className="text-3xl text-white font-bold">1</span>
              </div>
              <h2 className="text-2xl font-bold text-gray-800 mb-3">
                Questionário de Ativação de Mastócitos
              </h2>
              <p className="text-gray-600 mb-4">
                Avaliação de sintomas relacionados à ativação de mastócitos. Responda todas as perguntas sobre sintomas que você apresenta.
              </p>
              <div className="flex items-center text-blue-600 font-semibold">
                Iniciar questionário
                <svg className="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                </svg>
              </div>
            </div>
          </Link>

          {/* Questionário 2 */}
          <Link href="/questionario2">
            <div className="bg-white rounded-lg shadow-lg p-8 hover:shadow-xl transition-shadow cursor-pointer border-2 border-transparent hover:border-indigo-500">
              <div className="w-16 h-16 bg-indigo-500 rounded-full flex items-center justify-center mb-4">
                <span className="text-3xl text-white font-bold">2</span>
              </div>
              <h2 className="text-2xl font-bold text-gray-800 mb-3">
                Síndrome de Liberação de Mediadores dos Mastócitos
              </h2>
              <p className="text-gray-600 mb-4">
                Questionário diagnóstico com sistema de pontuação. Inclui avaliação de sintomas constitucionais, sistêmicos e laboratoriais.
              </p>
              <div className="flex items-center text-indigo-600 font-semibold">
                Iniciar questionário
                <svg className="w-5 h-5 ml-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
                </svg>
              </div>
            </div>
          </Link>
        </div>

        <div className="mt-12 bg-yellow-50 border-l-4 border-yellow-400 p-6 rounded">
          <div className="flex">
            <div className="flex-shrink-0">
              <svg className="h-6 w-6 text-yellow-400" fill="currentColor" viewBox="0 0 20 20">
                <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="ml-3">
              <p className="text-sm text-yellow-700">
                <strong>Aviso importante:</strong> Estes questionários são ferramentas de triagem clínica e não substituem uma consulta médica. Os resultados devem ser interpretados por um profissional de saúde qualificado.
              </p>
            </div>
          </div>
        </div>

        <footer className="mt-12 text-center text-gray-600 text-sm space-y-2">
          <p>© 2026 - Questionários de Avaliação Clínica | Apenas para uso médico profissional</p>
          <p className="text-gray-500">Desenvolvido por Leonardo Aziz</p>
        </footer>
      </div>
    </div>
  );
}
