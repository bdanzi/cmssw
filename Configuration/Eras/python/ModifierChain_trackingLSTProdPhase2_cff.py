import FWCore.ParameterSet.Config as cms

# offline Phase-2 tracking with LST, mkFit and the JetCore iteration (the HLT is not affected)
from Configuration.ProcessModifiers.offTrackingLST_cff import offTrackingLST
from Configuration.ProcessModifiers.seedingLST_cff import seedingLST
from Configuration.ProcessModifiers.trackingMkFitHighPtTripletStep_cff import trackingMkFitHighPtTripletStep
from Configuration.ProcessModifiers.jetCoreInPhase2_cff import jetCoreInPhase2
from Configuration.ProcessModifiers.splitClustersInPhase2Pixel_cff import splitClustersInPhase2Pixel
from Configuration.ProcessModifiers.trackingMkFitInitialStepPreSplitting_cff import trackingMkFitInitialStepPreSplitting

trackingLSTProdPhase2 = cms.ModifierChain(
    offTrackingLST,
    seedingLST,
    trackingMkFitHighPtTripletStep,
    jetCoreInPhase2,
    splitClustersInPhase2Pixel,
    trackingMkFitInitialStepPreSplitting,
)
