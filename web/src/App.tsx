import { useState } from "react"
import { LoginPage } from "./pages/LoginPage"

function App() {
  const [user, setUser] = useState<{ email: string; nome: string; perfil: string } | null>(null)

  return (
    <>
      {!user ? (
        <LoginPage onLogin={(userData) => setUser(userData)} />
      ) : (
        <div className="min-h-screen flex flex-col items-center justify-center bg-gray-50 text-center">
          <h1 className="text-3xl font-bold mb-4">
            Bem-vindo, {user.nome}!
          </h1>
          <p className="text-gray-600">Perfil: {user.perfil}</p>
          <button
            onClick={() => setUser(null)}
            className="mt-6 px-4 py-2 bg-blue-500 text-white rounded-md hover:bg-blue-600"
          >
            Sair
          </button>
        </div>
      )}
    </>
  )
}

export default App
