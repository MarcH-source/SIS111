//elaborar un algoritmo dado un numero limite = n de aleatorio entre 1 y 100, encontrar las coincidencias de x
import readline from 'node:readline/promises' ;
import {stdin as input, stdout as output } from 'node:process'
const rl = readline.createInterface({input, output})

function generar(limite: number){
    let numerosRan = new Array();
    for (let count=0;count<limite;count++){
        let numero = Math.floor(Math.random() * 100) + 1;
        numerosRan.push(numero);
    }
    return numerosRan;
}    
    
def buscar(x: number, limite: number){
    let coin = 0
    let aleatorios = generar(limite);
    aleatorios.forEach(element => {
        if(element==x): coin+=1
    })
    return {"mensaje":f"Numero de coincidencias para (x) es de: {coin}", "resultado":aleatorios}