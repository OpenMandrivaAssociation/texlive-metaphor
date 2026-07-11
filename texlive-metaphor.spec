%global tl_name metaphor
%global tl_revision 78632

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.0
Release:	%{tl_revision}.1
Summary:	Conceptual metaphors and their mappings
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/metaphor
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/metaphor.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/metaphor.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides commands that typeset conceptual metaphors and
their mappings, and it allows for the indexing of all metaphors and
metonyms in a document. The package requires imakeidx, kvoptions, and
tabularx

