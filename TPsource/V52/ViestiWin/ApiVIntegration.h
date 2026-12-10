#ifndef ApiVIntegrationH
#define ApiVIntegrationH

#include <Classes.hpp>

// Dual-build: define JAHONLINE_API (ViestiWin.cbproj default) for the live
// JAHOnline connection. Without it these wrappers are no-ops; no extra DLL.
#ifdef JAHONLINE_API
// Viesti header is ApiSaikeV.h (not ApiSaike.h) so bcc32 cannot pick the
// 3-arg HK prototype from cbHk and fail E2227 Extra parameter.
#include "ApiSaikeV.h"
#include "ApiIntegration.h"
#endif

namespace ApiVIntegration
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

	inline void IlmoitaTapahtuma(int kilpno, int osuus, int piste, int aikaSec)
	{
#ifdef JAHONLINE_API
		ApiIlmoitaTapahtuma(kilpno, osuus, piste, aikaSec);
#else
		(void)kilpno; (void)osuus; (void)piste; (void)aikaSec;
#endif
	}
}

#endif
