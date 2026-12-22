package com.mycompany.exo5tp3;

/*
 * Click nbfs://nbhost/SystemFileSystem/Templates/Licenses/license-default.txt to change this license
 * Click nbfs://nbhost/SystemFileSystem/Templates/Classes/Class.java to edit this template
 */

/**
 *
 * @author csa-computer
 */
public class note {
    protected String module;// protected permet l acces epuis la classe fille
    protected double notetp;
    protected double noteexam;
    public note(String module,double notetp,double noteexam){
        this.module=module;
        this.notetp=notetp;
        this.noteexam=noteexam;
    }
    public double moyenne(){
        return(this.notetp*0.4)+ (this.noteexam*0.6);
        
    }
}
