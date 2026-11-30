import FWCore.ParameterSet.Config as cms

# This modifier reverts the Phase-2 offline tracking to the previous default:
# legacy CA seeding, mkFit building only in initialStep, CKF building in the other iterations, no LST, no JetCore
trackingPhase2Legacy = cms.Modifier()
