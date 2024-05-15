# Reemplazo de persistencia

Acá iría código con el que generamos datos con los que trabajar en esta primera instancia del desarrollo. En la tercera entrega este código quedaría inutilizado.

## Ejemplos de generadores (otro dominio, en C#)


### Generador de categorías

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using Dominio.Models;


namespace Dominio.Services
{
    public class CategoriasService
    {
        private List<CategoriaLlamada> crearCategorias()
        {
            CategoriaLlamada[] categorias = new CategoriaLlamada[4];
            List<string> nombresCategorias = new List<string>() { "Categoría 1", "Categoría 2", "Categoría 3", "Categoría 4" };
            for (int i = 0; i < 4; i++)
            {
                categorias[i] = new CategoriaLlamada()
                {
                    nombre = nombresCategorias[i],
                    nroOrden = i + 1
                };
            }
            return categorias.ToList();
        }

        public List<CategoriaLlamada> getCategorias()
        {
            return crearCategorias();
        }
    }
}
```

### Generador de informaciones de un cliente

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using TPI_DSI_G4.Models;

namespace TPI_DSI_G4.Services
{
    public class InformacionesService
    {
        private List<InformacionCliente> crearInformaciones(List<Validacion> validaciones)
        {
            List<InformacionCliente> informaciones = new List<InformacionCliente>();
            for (int i = 0; i < validaciones.Count; i++)
            {
                var info = new InformacionCliente()
                {
                    datoAValidar = new Dictionary<string, string>()
                    {
                        { validaciones[i].audioMensajeValidacion, "Dato " + (i+1).ToString() }
                    }
                };
                informaciones.Add(info);
            }
            return informaciones;
        }

        public List<InformacionCliente> getInformaciones()
        {
            ValidacionesService val = new ValidacionesService();
            var validaciones = val.getValidaciones();
            return crearInformaciones(validaciones);
        }
    }
}
```

### Generador de clientes

```csharp
using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using Dominio.Models;

namespace Dominio.Services
{
    public class ClientesService
    {
        private List<Cliente> crearClientes(List<InformacionCliente> informaciones)
        {
            Random rand = new Random();
            List<string> nombresClientes = new List<string>() { "Pepe", "María", "Juan", "Marcela", "Pedro" };
            List<string> dnisClientes = new List<string>() { "230498234", "938475932", "345983945" };
            List<string> telefonosClientes = new List<string>() { "23049234098", "239482094280", "928349485798" };
            Cliente[] clientes = new Cliente[3];

            for (int i = 0; i < clientes.Count(); i++)
            {
                clientes[i] = new Cliente()
                {
                    nombreCompleto = nombresClientes[rand.Next(0, nombresClientes.Count())],
                    dni = dnisClientes[rand.Next(0, dnisClientes.Count())],
                    nroCelular = telefonosClientes[rand.Next(0, telefonosClientes.Count())],
                    informacionesCliente = informaciones
                };
            }
            return clientes.ToList();
        }

        public List<Cliente> GetClientes()
        {
            InformacionesService info = new InformacionesService();
            var informaciones = info.getInformaciones();

            return crearClientes(informaciones);
        }
    }
}
```
