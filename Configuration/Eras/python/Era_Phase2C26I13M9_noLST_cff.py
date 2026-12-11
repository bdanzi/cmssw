import FWCore.ParameterSet.Config as cms

from Configuration.Eras.Era_Phase2C26I13M9_cff import Phase2C26I13M9
from Configuration.Eras.ModifierChain_trackingLSTProdPhase2_cff import trackingLSTProdPhase2

Phase2C26I13M9_noLST = cms.ModifierChain(Phase2C26I13M9.copyAndExclude([trackingLSTProdPhase2]))
