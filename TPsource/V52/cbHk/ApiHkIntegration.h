// Pekka Pirila's sports timekeeping program (Finnish: tulospalveluohjelma)
// REST API Integration moduuli pääikkunaan
// Copyright (C) 2015 Pekka Pirila 

// This program is free software: you can redistribute it and/or modify
// it under the terms of the GNU General Public License as published by
// the Free Software Foundation, either version 3 of the License, or
// (at your option) any later version.

// KÄYTTO:
// 1. Lisää tämä tiedosto projektiin: TPsource\V52\cbHk\ApiHkIntegration.cpp
// 2. Lisää seuraava koodiin WinHk.cpp:n alussa:
//    #include "ApiHkIntegration.h"
// 3. Lisää WinHk.h:n julkisiin metodeihin:
//    void __fastcall ApiSettingsClick(TObject *Sender);
// 4. Lisää WinHk.cpp:n Initialisoi-funktioon (kilpailu auki):
//    TApiIntegration::GetInstance()->KilpailuAvattu();
// 5. Lisää WinHk.cpp:n FormClose-funktioon:
//    TApiIntegration::GetInstance()->Lopeta();

#ifndef ApiHkIntegrationH
#define ApiHkIntegrationH

#include <Classes.hpp>
#ifdef JAHONLINE_API
#include "ApiIntegration.h"
#include "ApiSaike.h"
#endif

//---------------------------------------------------------------------------
// Helpperi-funktiot API-integroimiseen pääikkunaan
// Dual-build: JAHONLINE_API (HkKisaWin.cbproj default). Without it, no-ops.
namespace ApiHkIntegration
{
	inline void AvaaMuokkausikkuna(HWND parentHandle)
	{
#ifdef JAHONLINE_API
		TApiIntegration::GetInstance()->AvaaMuokkausikkuna(parentHandle);
#else
		(void)parentHandle;
#endif
	}

	inline void Alusta()
	{
#ifdef JAHONLINE_API
		TApiIntegration::GetInstance()->Alusta();
#endif
	}

	inline void KilpailuAvattu()
	{
#ifdef JAHONLINE_API
		TApiIntegration::GetInstance()->KilpailuAvattu();
#endif
	}

	inline void KilpailuSuljettu()
	{
#ifdef JAHONLINE_API
		TApiIntegration::GetInstance()->KilpailuSuljettu();
#endif
	}

	inline void Lopeta()
	{
#ifdef JAHONLINE_API
		TApiIntegration::GetInstance()->Lopeta();
#endif
	}

	inline bool OnAktiivinen()
	{
#ifdef JAHONLINE_API
		return TApiIntegration::GetInstance()->OnAktiivinen();
#else
		return false;
#endif
	}

	inline void IlmoitaLasna(int kilpno)
	{
#ifdef JAHONLINE_API
		ApiIlmoitaLasna(kilpno);
#else
		(void)kilpno;
#endif
	}

	inline void IlmoitaTapahtuma(int kilpno, int piste, int aikaSec)
	{
#ifdef JAHONLINE_API
		ApiIlmoitaTapahtuma(kilpno, piste, aikaSec);
#else
		(void)kilpno; (void)piste; (void)aikaSec;
#endif
	}
}

//---------------------------------------------------------------------------
#endif
