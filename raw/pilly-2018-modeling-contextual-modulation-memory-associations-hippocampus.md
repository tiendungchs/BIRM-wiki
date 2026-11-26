---
title: "Modeling Contextual Modulation of Memory Associations in the Hippocampus"
source: "https://www.frontiersin.org/journals/human-neuroscience/articles/10.3389/fnhum.2018.00442/full"
author:
  - "[[Praveen K. Pilly]]"
  - "[[Michael D. Howard]]"
  - "[[Rajan Bhattacharyya]]"
published: 2018-11-09
created: 2026-11-25
description: "We present here a computational model of how memories can be contextually acquired and recalled in the hippocampus. Our adaptive contextual memory model comp..."
tags:
  - "clippings"
---
- Center for Human-Machine Collaboration, Information and Systems Sciences Laboratory, HRL Laboratories Malibu, CA, United States

Article metrics

[View details](#metrics)

15

Citations

6,7k

Views

1,9k

Downloads

## Abstract

We present a computational model of how memories can be contextually acquired and recalled in the hippocampus. Our adaptive contextual memory model comprises the lateral entorhinal cortex (LEC), the dentate gyrus (DG) and areas CA3 and CA1 in the hippocampus, and assumes external inputs about context that originate in the prefrontal cortex (PFC). Specifically, we propose that there is a top-down bias on the excitability of cells in the DG of the hippocampus that recruits a sub-population of cells to differentiate contexts, independent of experienced stimuli, expanding the “pattern separation” role typically attributed to the DG. It has been demonstrated in rats that if PFC is inactivated, both acquisition and recall of memory associations are impaired. However, PFC inactivation during acquisition of one set of memory associations surprisingly leads to subsequent facilitation of the acquisition of a conflicting set of memory associations in the same context under normal PFC operation. We provide here the first computational and algorithmic account of how the absence or presence of the top-down contextual biases on the excitability of DG cells during different learning phases of these experiments explains these data. Our model simulates PFC inactivation as the loss of inhibitory control on DG, which leads to full or partial activation of DG cells related to conflicting memory associations previously acquired in different contexts. This causes context-inappropriate memory traces to become active in the CA3 recurrent network and thereby the output CA1 area within the hippocampus. We show that these incongruous memory patterns proactively interfere with and slow the acquisition of new memory associations. Further, we demonstrate that pattern completion within CA3 in response to a partial cue for the recall of previously acquired memories is also impaired by PFC inactivation for the same reason. Pre-training the model with interfering memories in contexts different from those used in the experiments, simulating a lifetime of experiences, was crucial to reproduce the rat behavioral data. Finally, we made several testable predictions based on the model that suggest future experiments to deepen our understanding of brain-wide memory processes.

## 1\. Introduction

A defining characteristic of our daily lives is our ability to recall memories of experiences that occurred in arbitrary places, even from the distant past. So, a fundamental question is what enables the brain to represent these seemingly countless memories? It has been known for a long time that the hippocampus is critical for the formation of long-term declarative memories. Its main function is to rapidly bind together multi-modal cortical signals representing a current event into a memory engram (Poo et al., 2016), such that a partial cue presented later can trigger the reactivation of the corresponding engram and thereby the episodic memory recall (Marr, 1971; Squire and Alvarez, 1995). Distributed regions beyond the medial temporal lobe, such as the prefrontal cortex (PFC), are also known to be involved in memory processing, but their roles are computationally less clear. In this regard, the main goal of this article is to advance a computational account of how external contextual signals can modulate various aspects of associative memory encoding and recall in the entorhinal-hippocampal system. In support of our computational model, we present simulation results that replicate experimental data from rats related to regulating interference in the encoding and recall of context-based associative memories. That data showed that memory associations can be not only impaired but also facilitated by the inactivation of PFC under various conditions (Navawongse and Eichenbaum, 2013; Peters et al., 2013). In particular, if PFC is inactivated, both acquisition and recall of memory associations are impaired. However, PFC inactivation during acquisition of one set of memory associations surprisingly leads to subsequent facilitation of the acquisition of a conflicting set of memory associations in the same context under normal PFC operation. Furthermore, the typical advantage for learning a conflicting set of memory associations in a different context is lost under PFC inactivation.

Context is a high-level functional concept, more than simply a particular grouping of spatial locations. A set of items that need to be memorized together can signify a context, and so can a common set of task rules governing behavior in a given situation (Preston and Eichenbaum, 2013). In the Navawongse and Eichenbaum (2013) and Peters et al. (2013) experiments, contextual cues are supplied by placing the rats in rooms with different wallpapers or ambient odors that serve to functionally distinguish the varied memory-based responses. When a familiar context is recognized, PFC is thought to bias the retrieval of context-appropriate memories in the hippocampus to guide current behavior (Preston and Eichenbaum, 2013). PFC is generally agreed to be the brain region responsible for top-down executive control, able to filter out arbitrary task-irrelevant neural representations in distributed cortical areas with its widespread connectivity (Miller and Cohen, 2001). Several studies support the involvement of PFC in memory processing, with coordinated interactions between PFC and hippocampus (Siapas and Wilson, 1998; Jones and Wilson, 2005; Peyrache et al., 2009; Kim et al., 2011; Brincat and Miller, 2015).

It is well known that different subsets of hippocampal neurons are assigned to encode memories experienced in different contexts (Kubie and Muller, 1991; Leutgeb et al., 2004, 2005). Specifically, DG neurons encoding various memories in one context are not only sparse and distributed but also statistically independent from those encoding memories in a different context (Markus et al., 1995; Doboli et al., 2000; Chawla et al., 2005; Liu et al., 2012; Ramirez et al., 2013), and involve a local inhibitory circuit for context-based retrieval (Raza et al., 2017). Our model makes a direct link between these two sets of data, positing coordinated interactions between PFC and DG for contextualizing memories. In particular, we demonstrate that the experimental data from the PFC inactivation experiments can be simulated by adding an external biasing signal over DG granule cells to exert inhibitory control of their excitability, whereby an independent subset of cells are recruited for the acquisition and recall of memory associations experienced in a given context. Based on the Navawongse and Eichenbaum (2013) and Peters et al. (2013) experiments, we propose that this external biasing signal is present only when the PFC is online. We believe our computational work adds to the emerging understanding of brain-wide memory processes at the neural, circuit, and network levels.

## 2\. Model

Our memory model (see Figure [^1]) provides a computational account of how episodic memory associations can be encoded and retrieved in a context-sensitive manner. It employs rate-coded point neurons in multiple layers and subfields within the entorhinal-hippocampal system; namely, superficial (ECin) and deep (ECout) layers of lateral entorhinal cortex (LEC), dentate gyrus (DG), and areas CA3 and CA1 within the hippocampus. CA3 is modeled as a dense recurrent neural network where active cells comprising the current episodic experience learn to rapidly “auto-associate” (i.e., learn projections to themselves), which allows for pattern completion of the corresponding “engram” pattern when only a subset of them are activated subsequently. The lateral entorhinal cortical signals traverse the hippocampal circuitry from LEC to CA1 along two streams; namely, the direct (monosynaptic) pathway: ECin → CA1, and the indirect (trisynaptic) pathway: ECin → (DG and CA3), DG → CA3, CA3 → CA1 (Amaral and Witter, 1995). Our model builds on a previous hippocampal model proposed by Ketz et al. (2013) in the *emergent* neural network simulator (O'Reilly and Munakata, 2000; Aisa et al., 2008). The Ketz model differentially modulates these hippocampal pathways in different phases of the hippocampal theta rhythm as suggested by some prior computational models (Hasselmo et al., 2002; Kunec et al., 2005); see Douchamps et al. (2013) for pertinent data.

Figure 1

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0001.webp)

We have made several changes to the Ketz et al. (2013) model. Our key innovation is to instantiate different subsets of DG cells in different situational contexts. This is critical as it relates to our main hypothesis that the contextual recruitment of DG cells is governed by a top-down inhibitory control mechanism. We also made a number of technical changes to conform to known anatomy and physiology. First, synaptic plasticity in a majority of the connectivity (perforant path: ECin → {DG and CA3}; mossy fibers: DG → CA3; Schaffer collaterals: CA3 → CA1) is fully Hebbian (i.e., *k*<sub><i>hebb</i></sub> = 1.0 in Equation 6), and not a combination of Hebbian and error-driven learning that is heavily biased toward the latter, as in Ketz et al. (2013). Second, there are no EC-like “slots” (or groupings of cells) in CA1 coding individual input streams, as CA1 has conjunctive/episodic cells like CA3 (Leutgeb et al., 2004) that can develop and sustain even without CA3 inputs (Brun et al., 2002) in response to divergent perforant path projections from superficial layers of entorhinal cortex (Naber et al., 2001). Lastly, we removed ECout → CA1 backprojections, as there is little supporting evidence. Details of the model are described below in the Model Equations section.

## 3\. Experimental details

We now briefly describe how a contextual memory association is formed and recalled in our model. Suppose a rat enters context *A* for the first time and encounters two dishes *X*<sub>1</sub> and *Y*<sub>1</sub> with distinct odors. The experimenter has placed a reward only in one dish, say *X*<sub>1</sub>, and the rat is allowed to dig for the reward only from one dish in each trial. If by chance the rat chooses the baited dish and thereby obtains the reward, then an episodic memory is formed for context *A* that is composed of the association between the two odor cues of *X*<sub>1</sub> and *Y*<sub>1</sub> and the presence of reward in *X*<sub>1</sub> (i.e., { *X*<sub>1</sub>, *Y*<sub>1</sub>} → *X*<sub>1</sub>). As the memory of the rewarded event gets strengthened from several trials in context *A*, the rat gradually makes fewer errors in making the memory-guided choice whenever it encounters odor cues *X*<sub>1</sub> and *Y*<sub>1</sub> in context *A*. The rat can learn several other discrimination memories within the same context; e.g., { *X*<sub>2</sub>, *Y*<sub>2</sub>} → *X*<sub>2</sub>, { *X*<sub>3</sub>, *Y*<sub>3</sub>} → *X*<sub>3</sub>, and so on. In Experiment 1A of Peters et al. (2013) the rats were presented with a sequence of eight discrimination problems in random order on each day until they reached a criterion level of performance in terms of the number of correct choices across the eight pairs. The rats can also learn and remember a new set of odor discrimination problems in another context *B*. The context *B* -specific memories can exhibit different levels of overlap in the components of episodes from context *A*. In the experiment of Navawongse and Eichenbaum (2013), the rats were presented with the same pair of odor cues in context *B* (e.g., { *X*<sub>1</sub>, *Y*<sub>1</sub>}) but the baited dish was the opposite of that in context *A*; i.e., { *X*<sub>1</sub>, *Y*<sub>1</sub>} → *Y*<sub>1</sub>. And in Experiments 2 and 3 of Peters et al. (2013), the rats were required to learn a new set of odor discrimination problems either within the same context or a different context. Here the memories overlapped only in one component. In particular, one odor in each pair was retained and the reward prediction of this odor was reversed compared to the first set. For example, for the episode { *X*<sub>1</sub>, *Y*<sub>1</sub>} → *X*<sub>1</sub>, if *X*<sub>1</sub> were retained then the new rewarded event would be { *X*<sub>1</sub>, *Z*<sub>1</sub>} → *Z*<sub>1</sub>; whereas if *Y*<sub>1</sub> were retained then the new rewarded event would be { *Z*<sub>1</sub>, *Y*<sub>1</sub>} → *Y*<sub>1</sub>.

The three components of each odor discrimination memory (e.g., { *X*<sub>1</sub>, *Y*<sub>1</sub>} → *X*<sub>1</sub>) are represented by sparse distributed codes in distinct cortical populations upstream of the entorhinal-hippocampal system; see groups of neurons labeled *X*, *Y*, and *R* in Figure [^3]. In our simulations, each unique odor is assigned a randomly constructed binary bit pattern on a 6x4 grid with exactly six cells turned on (maximal activation of 1). Our model incorporates four independent contextual subsets of cells in DG (namely, DGa, DGb, DGc, and DGd), whose recruitment is controlled by direct modulation of cell excitability (see Figure [^1]). In the biological DG, there can be some minimal overlap among contextual ensembles, and new ensembles can constantly be created due to neurogenesis (Luu et al., 2012); so our model is only a very simple test of the concept. In particular, the excitability of context-inappropriate DG cells is temporarily suppressed by raising the maximal conductance of their lateral inhibitory channels (namely, ̄gi $\overset{̄}{g_{i}}$ in Equation 2); see Table [^2]. When PFC is inactivated, there is a loss of this contextual inhibitory control over the DG. In other words, the excitability of all DG cells remains at normal levels without any top-down relative bias for a particular contextual ensemble.

Table 1

| **Parameter** | **Equation** | **LEC (II/III, V/VI)** | **DG** | **CA3,CA1** |
| --- | --- | --- | --- | --- |
| ̄gl $\overset{̄}{g_{l}}$ | (2) | 0.1 | 0.1 | 0.1 |
| ̄ge $\overset{̄}{g_{e}}$ | (2) | 1 | 1 | 1 |
| ̄gi $\overset{̄}{g_{i}}$ | (2) | 1 | 1 or 5 | 1 |
| (Υ, θ) | (4) | (100, 0.5) | (100, 0.5) | (100, 0.5) |
| (*E*<sub><i>l</i></sub>, *E*<sub><i>e</i></sub>, *E*<sub><i>i</i></sub>) | (2) | (0.3, 1, 0.25) | (0.3, 1, 0.25) | (0.3, 1, 0.25) |
| *V*<sub><i>rest</i></sub> | (2) | 0.3 | 0.3 | 0.3 |
| *q* | (5) | 0.25 | 0.25 | 0.25 |
| *kinkWTA* | (5) | 25% | 1% | 2.5% |

Model parameters.

*Values for various parameters in each sub-region within our entorhinal-hippocampal model that were used to simulate the experimental data related to the effects of PFC inactivation on memory encoding and recall behavior. Parameter values for the connections among various sub-regions are provided in Table [^4]. Note that all sub-regions share the same parameter values, except for the level of sparseness in activity (namely, k in Equation 5). Consistent with data (Jung and McNaughton, 1993; Chawla et al., 2005), DG is the sparsest compared to CA3 and CA1 in the hippocampus (archicortex), which are still less sparse relative to the superficial and deep layers of LEC (neocortex). And note ̄gi $\overset{̄}{g_{i}}$ is set to 1 for the DG ensemble assigned to a current context and set to 5 for other DG ensembles assigned to other contexts*.

Figure 2

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0002.webp)

Context *A* is used to simulate the data for Experiments 1A and 1B in Peters et al. (2013), while contexts *A* and *B* are both employed for the other experiments. We devised a simple scheme to emulate the innumerable contexts the rats may have experienced in their lifetimes, for which they have formed memories that could potentially interfere with encoding stimuli in these contexts. For this purpose, two odor discrimination lists with high interference (overlap of one odor in each problem presented in the contexts at hand) were designed. Simulated rats acquired these lists for five blocks each in the other two contexts *C* and *D* before the experimental manipulations. See section 3.1 for how each simulated rat was instantiated.

For all experiments, the retrieval performance *P* (%) in response to each discrimination problem was assessed by using a similarity metric based on the root mean squared error (RMSE), *E*, between the correct pattern *R*<sub><i>targ</i></sub> and the pattern *R*<sub><i>out</i></sub> recalled in the third field of the deep layers of LEC (ECout), which represents the cortical read-out of the hippocampal recall process, as follows:

**(1)** P(%)=min(50%,100×(1−E)100.510+(1−E)10),$P \left(\%\right) = m i n \left(50 \% , 100 \times \frac{\left(1 - E\right)^{10}}{0.5^{10} + \left(1 - E\right)^{10}}\right) ,$

(1)

where *E* is in the range 0−1. Note Equation 1 ensures that chance performance is 50%, as the rats have to choose between two odors for each discrimination problem. We now briefly describe how each of the experiments was simulated.

Navawongse and Eichenbaum (2013): Simulated rats (*N* = 10) learned a list of odor discrimination memories ({ *X*<sub><i>i</i></sub>, *Y*<sub><i>i</i></sub>} → *X*<sub><i>i</i></sub>/ *Y*<sub><i>i</i></sub>, i = 1…8) in context *A* across several blocks until criterion performance was achieved (i.e., 90% accuracy in two consecutive blocks) and then learned a list of conflicting associations ({ *X*<sub><i>i</i></sub>, *Y*<sub><i>i</i></sub>} → *Y*<sub><i>i</i></sub>/ *X*<sub><i>i</i></sub>, i = 1…8) in context *B* to criterion. This training phase was followed by blocks of test trials ({ *X*<sub><i>i</i></sub>, *Y*<sub><i>i</i></sub>} →?, i = 1…8) in each context to assess memory retrieval performance with saline or muscimol injections into PFC. As mentioned above, we simulated the muscimol condition by allowing all DG ensembles to potentially become active (with a lower ̄gi $\overset{̄}{g_{i}}$), whereas we simulated the saline (control) condition by selectively increasing ̄gi $\overset{̄}{g_{i}}$ for all DG ensembles except the one that is pertinent to the current context. We also simulated prior experiences that could potentially interfere with the new memories of the experiment by pre-training the rats on interfering lists of discrimination problems in contexts *C* and *D* for 10 blocks each (*C*:{ *X*<sub><i>i</i></sub>, *Z*<sub><i>i</i></sub>} → *X*<sub><i>i</i></sub>/ *Z*<sub><i>i</i></sub>, *i* = 1…8); (*D*:{ *Z*<sub><i>i</i></sub>, *Y*<sub><i>i</i></sub>} → *Z*<sub><i>i</i></sub>/ *Y*<sub><i>i</i></sub>, i = 1…8).

Peters et al. (2013) – Experiment 1A: Simulated rats (*N* = 10 for normal PFC \[control\]; *N* = 10 for inactivated PFC \[muscimol\]) learned a list of odor discrimination memories ({ *X*<sub><i>i</i></sub>, *Y*<sub><i>i</i></sub>} → *X*<sub><i>i</i></sub>/ *Y*<sub><i>i</i></sub>, *i* = 1…8) in context *A* across several blocks until criterion performance was achieved (i.e., 90% accuracy in two consecutive blocks). Each discrimination problem was presented once per block in random order. Muscimol rats had their PFC inactivated only during the first three training blocks. For each rat, once criterion was reached, four test blocks were conducted to assess memory retrieval performance. As in the experiment, PFC inactivation was applied to the first three test blocks for the simulated control rats only. We simulated prior experiences that could potentially interfere with the new memories of the experiment by pre-training the rats on interfering lists of discrimination problems in contexts *C* and *D* for 10 blocks each (*C*:{ *X*<sub><i>i</i></sub>, *Z*<sub><i>i</i></sub>} → *X*<sub><i>i</i></sub>/ *Z*<sub><i>i</i></sub>, *i* = 1…8); (*D*:{ *Z*<sub><i>i</i></sub>, *Y*<sub><i>i</i></sub>} → *Z*<sub><i>i</i></sub>/ *Y*<sub><i>i</i></sub>, *i* = 1…8).

Peters et al. (2013) – Experiment 1B: Simulated rats (*N* = 10 for normal PFC \[control\]; *N* = 10 for inactivated PFC \[muscimol\]) were trained to learn one odor discrimination problem at a time to criterion ({ *X*<sub><i>i</i></sub>, *Y*<sub><i>i</i></sub>} → *X*<sub><i>i</i></sub>/ *Y*<sub><i>i</i></sub>, *i* = 1…10), unlike the concurrent acquisition in Experiment 1A. The relative order for acquiring the memories was chosen randomly for each rat. For muscimol rats, all training trials occurred under PFC inactivation. We also simulated prior experiences that could potentially interfere with the new memories of the experiment by pre-training the rats on interfering lists of discrimination problems in contexts *C* and *D* for 10 blocks each (*C*:{ *X*<sub><i>i</i></sub>, *Z*<sub><i>i</i></sub>} → *X*<sub><i>i</i></sub>/ *Z*<sub><i>i</i></sub>, *i* = 1…8); (*D*:{ *Z*<sub><i>i</i></sub>, *Y*<sub><i>i</i></sub>} → *Z*<sub><i>i</i></sub>/ *Y*<sub><i>i</i></sub>, *i* = 1…8).

Peters et al. (2013) – Experiment 2: Simulated rats (*N* = 40) were first trained in context *A* to learn to criterion the same list of discrimination problems that was used for Experiment 1A. They were then trained on a new list of memories for five blocks. As mentioned earlier, these two lists conflicted as follows: for each context *A* memory (say, { *X*<sub>1</sub>, *Y*<sub>1</sub>} → *Y*<sub>1</sub>), one of the two odor cues was randomly replaced by a new cue (say, *W*<sub>1</sub> instead of *Y*<sub>1</sub>) and the reward prediction of the remaining cue from context *A* (i.e., *X*<sub>1</sub>) was reversed leading to { *X*<sub>1</sub>, *W*<sub>1</sub>} → *X*<sub>1</sub>. Rats were exposed to List 2 either in the same context *A* (*N* = 10) or a different context *B* (*N* = 10), with either a normal (*N* = 10) or an inactivated (*N* = 10) PFC. In other words, this experiment employed a 2x2 design with the following subsets of rats: control – different context, control – same context, muscimol – different context, and muscimol – same context. As in Experiment 1A, muscimol rats had their PFC inactivated only for the first three blocks to learn List 2. We also simulated prior experiences that could potentially interfere with the new memories of the experiment by pre-training the rats on interfering lists of discrimination problems in contexts *C* and *D* for 10 blocks each (*C*:{ *X*<sub><i>i</i></sub>, *Z*<sub><i>i</i></sub>} → *X*<sub><i>i</i></sub>/ *Z*<sub><i>i</i></sub>, *i* = 1…8); (*D*:{ *Z*<sub><i>i</i></sub>, *Y*<sub><i>i</i></sub>} → *Z*<sub><i>i</i></sub>/ *Y*<sub><i>i</i></sub>, *i* = 1…8).

Peters et al. (2013) – Experiment 3: Simulated rats (*N* = 10 for normal PFC \[control\]; *N* = 10 for inactivated PFC \[muscimol\]) were first trained in context *A* for five blocks with the same list of discrimination problems used in Experiment 1A, and then trained on the second, conflicting list from Experiment 2 for five blocks in the same context *A*. PFC inactivation for the muscimol group occurred only during the first three training blocks for List 1. We also simulated prior experiences that could potentially interfere with the new memories of the experiment by pre-training the rats on interfering lists of discrimination problems in contexts *C* and *D* for 10 blocks each (*C*:{ *X*<sub><i>i</i></sub>, *Z*<sub><i>i</i></sub>} → *X*<sub><i>i</i></sub>/ *Z*<sub><i>i</i></sub>, *i* = 1…8); (*D*:{ *Z*<sub><i>i</i></sub>, *Y*<sub><i>i</i></sub>} → *Z*<sub><i>i</i></sub>/ *Y*<sub><i>i</i></sub>, *i* = 1…8).

### 3.1. Model equations

We now provide structural and functional details of our model, including values for the various parameters. The model simulates associative memory formation and recall using dynamic sparse ensemble codes and activity-dependent synaptic plasticity in the recurrent connections within the hippocampus. Simulations were performed in the *emergent* neural network simulator (O'Reilly and Munakata, 2000; Aisa et al., 2008), whose underlying equations are described in detail below. Following Ketz et al. (2013), we simulated a cycle of three different phases of hippocampal processing during each trial of memory formation; namely, first and second halves of the *minus* phase, followed by the *plus* phase. In the first half of the *minus* phase, the trisynaptic pathway is suppressed, inhibiting the CA3-based recall of previous memories. But the monosynaptic pathway is still active, which enables the activity pattern in CA1 (decoupled from CA3) to be learned as an auto-encoded representation of the EC inputs. In the second half of the *minus* phase, the monosynaptic pathway is suppressed in favor of the trisynaptic pathway. Memory recall thus coincides with the second half of the *minus* phase, when the system expectation is registered in ECout as a result of pattern completion in CA3. In this way, CA1 activity is controlled by different input streams in the different *minus* phases. The *emergent* framework also posits a *plus* phase that is similar to the first half of the *minus* phase but with ECout clamped to the incoming cortical patterns representing the memory association (in the streams for the input cues and the rewarded cue). The patterns in the cortical areas upstream to ECin are clamped during all phases in each trial.

During memory acquisition, the synaptic weights in the network change in an activity-dependent manner at the end of the *plus* phase using a combination of Hebbian and error-driven learning. For Hebbian learning, the weight changes depend on just the *plus* phase activities. For error-driving learning, the weight changes for connections depend on activities in the *plus* phase and the corresponding *minus* phase. In particular, synaptic weight changes in the monosynaptic pathway (ECin → CA1, CA1 → ECout, ECout → ECin) depend on activities in the *plus* phase and the first half of the *minus* phase. Of particular importance, during memory acquisition, the CA3 → CA1 connections are adapted such that the pattern-completing CA3 activity can reproduce the auto-encoded representation in CA1 during subsequent cue-based recall. There are now more biologically plausible implementations of error-driven learning for training multi-layered recurrent neural networks (Liao et al., 2016; Lillicrap et al., 2016; Hassabis et al., 2017; Scellier and Bengio, 2017; Whittington and Bogacz, 2017) without requiring matching feedforward and feedback connectivity and non-local information for updating weights.

The model equations are described next, and values for various model parameters are listed in Tables [^2], [^4]. The membrane potential *V*<sub><i>m</i></sub> of a given model cell is defined by Equation 2 that obeys shunting dynamics within a recurrent competitive network:

**(2)** dVm(t)dt=τ\[¯gl(El−Vm(t))+ge(t)¯ge(Ee−Vm(t)) +gi(t)¯gi(Ei−Vm(t))\],$\begin{matrix}\frac{d V_{m} \left(t\right)}{d t} = \tau \left[\right. \left(\bar{g}\right)_{l} \left(E_{l} - V_{m} \left(t\right)\right) + g_{e} \left(t\right) \left(\bar{g}\right)_{e} \left(E_{e} - V_{m} \left(t\right)\right) \\ + g_{i} \left(t\right) \left(\bar{g}\right)_{i} \left(E_{i} - V_{m} \left(t\right)\right) \left]\right. ,\end{matrix}$

(2)

where τ scales the rate of the cell's temporal integration; ̄gl $\overset{̄}{g_{l}}$ is the constant conductance of the leak *Cl*<sup>−</sup> channel; *E*<sub><i>l</i></sub> is the reversal potential of the leak channel; ̄ge $\overset{̄}{g_{e}}$ is the maximal conductance of each excitatory channel and *E*<sub><i>e</i></sub> is the corresponding reversal potential; ̄gi $\overset{̄}{g_{i}}$ is the maximal conductance of each inhibitory channel and *E*<sub><i>i</i></sub> is the corresponding reversal potential; *g*<sub><i>e</i></sub> is the net synaptic weight of excitatory channels controlled by cells either within the network or from other networks; and *g*<sub><i>i</i></sub> is the net synaptic weight of inhibitory channels controlled by cells within the network. Equation 2 was numerically integrated using Euler's forward method with a fixed time step Δ *t* = 1 ms. The net excitatory synaptic weight *g*<sub><i>e</i></sub> is defined as follows:

**(3)** ge(t)=∑j∑h(rj∑krk)ajwhj,$\begin{aligned}g_{e} \left(t\right) = \underset{j}{\sum} \underset{h}{\sum} \left(\frac{r_{j}}{\underset{k}{\sum} r_{k}}\right) a_{j} w_{h}^{j} ,\end{aligned}$

(3)

where whj $w_{h}^{j}$ is the synaptic weight of the excitatory projection from the *h*<sup><i>th</i></sup> cell in the *jth* network; *r*<sub><i>j</i></sub> is the relative weight for the *jth* network that is normalized by net relative weight for all incoming networks; and *a*<sub><i>j</i></sub> is the absolute scaling parameter for the projections from the *jth* network. The output activity *y* (*t*) of the cell is computed using an activation function that operates on the membrane potential as follows:

**(4)** y(t)=χ1+χ,with χ=Υ\[Vm(t)−θ\]+,$\begin{aligned}y \left(t\right) = \frac{\chi}{1 + \chi} , \text{with} \chi = Y \left[V_{m} \left(t\right) - \theta\right]_{+} ,\end{aligned}$

(4)

where Υ is a scaling parameter; θ is the activity threshold on the membrane potential; and \[ \]<sub>+</sub> denotes the half-wave rectifier function. The net inhibitory synaptic weight *g*<sub><i>i</i></sub> is a constant for all cells within the network such that only a given proportion of the cells (say, the top *k*) exhibit non-zero activities at any moment, and is defined as follows:

**(5)** gkθ=gēge(Ee−θ)+̄gl(El−θ)θ−Ei,andgi(t)=gk+1θ+q(gkθ−gk+1θ),$\begin{aligned}g_{\theta}^{k} = \frac{g_{e} \overset{̄}{g_{e}} \left(E_{e} - \theta\right) + \overset{̄}{g_{l}} \left(E_{l} - \theta\right)}{\theta - E_{i}} , \text{and} g_{i} \left(t\right) = g_{\theta}^{k + 1} + q \left(g_{\theta}^{k} - g_{\theta}^{k + 1}\right) ,\end{aligned}$

(5)

where 0 < *q* < 1, gkθ $g_{\theta}^{k}$ is the threshold inhibition for the cell with the *k*<sup><i>th</i></sup> most activity in the network. These equations to determine *g*<sub><i>i</i></sub>, thus, implement *k* -Winner Take All (kWTA) inhibition leading to distributed representations with variable sparsities (O'Reilly and Munakata, 2000). They provide a simple computational approximation to the function of feedback inhibitory interneurons in real neural networks.

Table 2

| **Projections between brain regions** | **Connectivity** | ***k*<sub><i>hebb</i></sub> (Equation 6)** | **Weight scale (absolute, relative)** |
| --- | --- | --- | --- |
| LEC II/III → DG (perforant path) | *p* = 25% | 1 | (1, 1) |
| LEC II/III → CA3 (perforant path) | *p* = 25% | 1 | (1, 1) |
| LEC II/III → CA1 (perforant path) | *p* = 25% | 0.05 | (1, 1) |
| DG → CA3 (mossy fibers) | *p* = 4% | 1 | (10, 3.5) |
| CA3 → CA1 (Schaffer collaterals) | full | 1 | (5, 1) |
| CA1 → LEC VI/VI (recurrent collaterals) | full | 0.05 | (1, 2) |
| LEC VI/VI → LEC II/III (intracortical) | one-to-one | 0.05 | (1, 1) |

Model connectivity.

*Details of the connections among various sub-regions within our entorhinal-hippocampal model, including the type of connectivity \[namely, one-to-one, full (each-to-all), random with probability\], the proportion of Hebbian learning compared to error-driven learning (0 ≤ k<sub>hebb</sub> ≤ 1 in Equation 6), and the values for absolute scaling parameter and relative weight (see a<sub>j</sub> and r<sub>j</sub> in Equation 3). Parameter ϵ, which scales the rate of learning, is set to 0.01 for all connections*.

All membrane potentials are initialized to *V*<sub><i>rest</i></sub> at the start of each trial. But model CA1 cells are reset to *V*<sub><i>rest</i></sub> at the start of each of the three theta phases in every trial. Additionally, cell activities in the deep layers of LEC (namely, ECout) are clamped during the *plus* phase (in the encoding trials) to the incoming pattern in the high-level cortical area upstream to LEC. In every encoding trial the three phases proceed in sequence as follows, each with a fixed number of time steps to allow for the activities to settle: first half of *minus* phase (30 steps) → second half of *minus* phase (30 steps) → *plus* phase (30 steps).

The adaptive weights, wjh $w_{h}^{j}$, of the excitatory synaptic connection from the *h*<sup><i>th</i></sup> cell in the *jth* network are updated at the end of *plus* phase in each encoding trial using a combination of Hebbian learning and error-driven learning (O'Reilly and Munakata, 2000):

**(6)** Δwjh=ϵ\[khebb(Δwhebb)+(1−khebb)(Δwerr)\],$\begin{aligned}\Delta w_{h}^{j} = \epsilon \left[k_{h e b b} \left(\Delta w_{h e b b}\right) + \left(1 - k_{h e b b}\right) \left(\Delta w_{e r r}\right)\right] ,\end{aligned}$

(6)

where 0 ≤ *k*<sub><i>hebb</i></sub> ≤ 1, ϵ scales the rate of learning; and *k*<sub><i>hebb</i></sub> is a parameter that determines the proportion of Hebbian learning compared to error-driven learning in the mixture. The Hebbian (Δ *w*<sub><i>hebb</i></sub>) and error-driven (Δ *w*<sub><i>err</i></sub>) weight updates are defined as follows:

**(7)** Δwhebb=y+(x+h,j−wjh),$\begin{aligned}\Delta w_{h e b b} = y^{+} \left(x_{h , j}^{+} - w_{h}^{j}\right) ,\end{aligned}$

(7)

**(8)** Δwerr=(x+h,jy+)−(x−h,jy−),$\begin{aligned}\Delta w_{e r r} = \left(x_{h , j}^{+} y^{+}\right) - \left(x_{h , j}^{-} y^{-}\right) ,\end{aligned}$

(8)

where *x*<sub><i>h, j</i></sub> is the activity of the projecting cell, and the superscripts + and – correspond to activities at the end of the *plus* phase and the applicable *minus* phase, respectively. Equation 7 is a variant of Hebbian learning that prevents the weights from growing without bounds (Grossberg, 1976; Rumelhart and Zipser, 1986; O'Reilly and Munakata, 2000). It ensures the selective strengthening of projections from those input cells that are consistently co-active with the post-synaptic cell during the *plus* phase. Equation 8, which is equivalent to the contrastive Hebbian learning rule (Hinton, 1990), ensures gradual matching between the activities at the end of *minus* (expectation) and *plus* (output) phases. The error-driven weight updates and the weights themselves are subject to soft bounding between the limits of 0 and 1. The weights of all present projections for each simulated rat are initialized at the beginning of experience by random sampling from a uniform distribution with mean 0.5 and variance 0.25; see Table [^4] for probabilities related to sparse connectivity in the perforant path and mossy fiber projections.

## 4\. Results and explanation

This section presents the simulation results of our model that explain the data from the odor discrimination experiments (Navawongse and Eichenbaum, 2013; Peters et al., 2013), which reveal the top-down modulation of context-based memory associations in the hippocampus and highlight the distributed nature of memory processes. With independent pools of DG cells that are facilitated one at a time for a given context under normal operation, our model can successfully retrieve context-appropriate memories and correctly discriminate in response to various pairs of odor cues. Even if the same stimulus is experienced in different contexts (say, odor *X*<sub>1</sub>), varied and potentially conflicting associations can nevertheless be learned (e.g., *X*<sub>1</sub> ↔ *Y*<sub>1</sub> in context *A*; *X*<sub>1</sub> ↔ *Z*<sub>1</sub> in context *B*); see **Figure 6** for an illustrated explanation. This is possible despite the direct perforant path projections from the input layers of LEC (ECin) to CA3 and CA1. Our model is capable of forming and recalling contextual memories, because not only are the different contexts distinguished within the DG, but also the mossy fiber projections from DG to CA3 are the strongest relative to other connections to CA3 cells (namely, EC → CA3 and CA3 → CA3); see Table [^4].

### 4.1. How contextual bias affects memory

It is well accepted that DG plays a crucial role in mediating the important sub-function of “pattern separation” by virtue of sparse connectivity in its perforant path projections from EC, its much larger size compared to the input EC layers, and its sparse distributed activity (Marr, 1971; Jung and McNaughton, 1993; Treves and Rolls, 1994; McClelland et al., 1995). There is a variety of evidence that the DG helps to distinguish similar memories experienced in different contexts. The degree of overlap among sets of DG cells that get activated for various memories within two different contexts is just 1%, which is much less than the 30% overlap in CA1 (Thompson and Best, 1989; Ramirez et al., 2013). Moreover, the selection of a new ensemble of DG cells can be triggered by exposure to a new environment or change in the behavioral task (Chawla et al., 2005; Leutgeb et al., 2007; Satvat et al., 2011; Schmidt et al., 2012; Deng et al., 2013).

With its random network comprising extensive recurrent collaterals (Amaral and Witter, 1989), CA3 underlies the crucial sub-functions of “auto-association” during encoding and “pattern completion” during cue-triggered retrieval (Marr, 1971; Treves and Rolls, 1994). Recurrent connections among CA3 cells that are simultaneously activated by a current event are selectively strengthened in an activity-dependent manner, which thereby subsequently support pattern completion in response to a partial cue (McNaughton and Morris, 1987; Nakazawa et al., 2002). As noted above, DG projects to CA3 with extremely sparse but potent mossy fibers (Henze et al., 1997) contributing to auto-association and pattern completion to minimize interference from similar memories (Leutgeb et al., 2007). We propose that all these properties work in conjunction with, and are further enhanced, by the additional contextual recruitment of DG cells; see also Deng et al. (2013). In other words, the mossy fibers from DG to CA3 bias the selection of the appropriate attractor state within the CA3 recurrent network in response to cues shared between multiple familiar contexts.

Given the specifics of the intra-hippocampal connectivity (see Figure [^1] and Table [^4]), context-specific subsets could also be triggered in CA3 and CA1 downstream from DG. However, CA3 and CA1 would exhibit an appreciable overlap among cells participating in different contexts (Thompson and Best, 1989; Ramirez et al., 2013) owing to their smaller sizes and more densely distributed activities compared to DG. We hypothesize that the contextual mossy fibers from DG to CA3 can bias the selection of the appropriate attractor state within the CA3 recurrent network in response to cues shared among multiple familiar contexts. As in the experiment of Navawongse and Eichenbaum (2013)), our simulated rats learned to perform the contextual odor discrimination task almost perfectly. And they exhibited highly impaired performance when their PFC was inactivated \[*t*<sub>(9)</sub> = 33.52, *p* = 0; see Figure [^5]\]. The ability to learn one or more memory associations in the same or different contexts for subsequent robust behavioral recall indicates the presence of stable attractor states in the CA3 recurrent network. Figure [^6] shows the activity patterns recalled by a representative simulated rat for the correct choice in response to each pair of odors in both contexts with and without PFC inactivation during the test blocks. The Control column shows the recalled patterns for normal PFC operation, which faithfully match the corresponding trained *R* patterns. The Muscimol column shows the recalled patterns when PFC is inactivated, and it appears that the recalled patterns are a random choice between the corresponding patterns for contexts *A* and *B*, and not a mixture of the two contexts.

Figure 3

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0003.webp)

Figure 4

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0004.webp)

### 4.2. Concurrent and blocked acquisition of memories

Figure [^7] compares the results of our model simulation with the data from Experiment 1A of Peters et al. (2013), which shows that PFC inactivation can affect the ability to discriminate various pairs of odors even if they have only been presented in a single context. The model simulated 10 control rats and 10 muscimol rats, with each simulated rat being presented with a sequence of eight discrimination problems in random order on each epoch until a criterion level of performance was reached. The performance data of the simulated rats from the first three training blocks was analyzed using a two-way repeated measures ANOVA with inactivation condition and training block as factors. Both simulated control and muscimol rats showed evidence of learning, with a significant main effect of training block \[*F*<sub>(2, 54)</sub> = 94.49, *p* = 0\], as in the data (see Figures ). And similar to the data, simulated muscimol rats learned the memory associations less accurately than simulated control rats initially, with a significant main effect of inactivation condition \[*F*<sub>(1, 54)</sub> = 119.64, *p* = 0\]. Also matching the data, there was no interaction between PFC inactivation and training block in our model \[*F*<sub>(2, 54)</sub> = 0.56, *p* = 0.5737\]. The performance data of the simulated rats from the first three test blocks, after concurrent acquisition to criterion performance, was also analyzed using a two-way repeated measures ANOVA with inactivation condition and training block as factors. As in the data, muscimol infusion for the simulated control rats severely impaired their ability to recall well-formed memories, with a significant main effect of inactivation condition \[*F*<sub>(1, 54)</sub> = 654.09, *p* = 0; see Figures \]. Finally, when PFC inactivation ceased in these simulated control rats for the last test block, retrieval behavior returned to about the same level as the simulated muscimol rats, as seen in the data.

Figure 5

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0005.webp)

Figure [^8] illustrates our explanation for the impairment of memory encoding and retrieval that results from PFC inactivation. In the absence of inhibitory control by top-down contextual signals (see Figure [^8], lower right panels), various sorts of context-inappropriate memory traces simultaneously emerge in the subfields of the hippocampus. In our model, the cause of these interfering signals is the indiscriminate activation of cells within the multiple contextual ensembles in DG to varying degrees in response to the current input. These DG traces promote the activation of their corresponding attractor states within the CA3 recurrent network via their previously tuned mossy fiber projections. The presence of multiple potential CA3 attractor states proactively conflicts with the auto-associative learning of the relevant activity pattern within CA3 during encoding. In particular, CA3 could randomly slip into one of the attractor states in each training trial. As a result, the trial-to-trial learning of CA3-to-CA1 Schaffer collaterals will be slower because of the lack of consistency in the CA3 activity pattern for the same discrimination problem across multiple acquisition trials while the PFC is inactivated. Moreover, the tuned Schaffer collaterals from CA3 cells to CA1 cells, and the tuned connections from CA1 cells to ECout cells, representing a previously encoded memory engram (to which CA3 converged) will also offer some inertia to the formation of the new memory. Thus, the consequent activation of conflicting memory traces in CA3 not only slows the learning of new contextual memories (see Figure [^8], right panel in second row), but also impairs the cue-based retrieval of previously learned context-specific memories. Similar to encoding under PFC inactivation, during recall as well, there would be competition among multiple potential attractor states within CA3. Further, it is possible that the CA3 recurrent network may not converge to any previously learned memory engram owing to the fragmentary nature of the activated traces within various DG pools. In any case, the previously tuned CA3 → CA1 and CA1 → ECout projections will likely interfere with the generation of the correct recall pattern in the output layers of LEC (Figure [^8], lower right).

Figure 6

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0006.webp)

Our model also simulates the data from Experiment 1B of Peters et al. (2013), in which rats learned each odor discrimination memory one at a time to criterion before training on another in the set (see Figure [^9]). As in the data, simulated muscimol rats were slower overall in acquiring the memories \[trials to criterion difference: *t*<sub>(18)</sub> = −3.85, *p* = 0.0012\], and less accurate through their blocked acquisition \[percent correct difference: *t*<sub>(18)</sub> = 2.52, *p* = 0.022\]. When the odor discrimination problems were separated into the best and worst halves according to the number of trials to criterion, the model shows a significant interaction between the discrimination difficulty and inactivation condition factors \[*F*<sub>(1, 36)</sub> = 21.03, *p* = 0.0051; two-way repeated measures ANOVA\], as in the data. Peters et al. (2013) interpreted this data as implying that PFC is not critical when acquiring memories one at a time in a single context, but that PFC is essential when many discrimination problems are to be learned and remembered at the same time. In contrast, our simulations suggest that interference from older memories is potentially present even for blocked acquisition of single memories, and the strength of interference is not equal for all memories. In addition, the encoding process cannot be equal for all memories. It depends on the particular high-level cortical patterns that need to be encoded and the precise connectivity structure within the entorhinal-hippocampal system at the time of encoding. In other words, each discrimination problem does not have the same exact probability of being encoded. Thus, any untuned discrepancies between the experimental and simulated data, such as the differences in Day 1 performance between the saline and muscimol conditions for the concurrent acquisition of memories (see Figure [^7]) and in the overall number of trials to criterion for the blocked acquisition of memories (see Figure [^9]), are likely due to the particular neural codes chosen for the high-level cortical representation of the odor cues, the particular values chosen for the various parameters, and the particular initial entorhinal-hippocampal connectivity that was randomly sampled for each simulated rat, among others.

Figure 7

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0007.webp)

### 4.3. Acquisition of conflicting memories

Our simulations match the data from Experiment 2 of Peters et al. (2013), which is related to the effects of PFC inactivation on the dynamics of acquiring conflicting memories in the same and different contexts (see Figure [^10]). We simulate the data from control rats on the well-known effect of slower learning in a context where conflicting memories were previously formed (Barnes and Underwood, 1959). In this experiment, the rats were required to learn a new set of odor discrimination problems either within the same context or a different context, with and without PFC inactivation, where the new set conflicted with the set used in Experiment 1A. Here the memories of the two lists overlapped in one component, so that one odor in each *X*<sub>1</sub>, *Y*<sub>1</sub> pair was retained and the reward prediction was reversed compared to the first set. For example, for the episode { *X*<sub>1</sub>, *Y*<sub>1</sub>} → *X*<sub>1</sub>, if *X*<sub>1</sub> were retained then the new event would be { *X*<sub>1</sub>, *Z*<sub>1</sub>} → *Z*<sub>1</sub>; whereas if *Y*<sub>1</sub> were retained then the new event would be { *Z*<sub>1</sub>, *Y*<sub>1</sub>} → *Z*<sub>1</sub> (*Z*<sub>1</sub> is a new pattern, distinct from either *X*<sub>1</sub> or *Y*<sub>1</sub>). The four different groups of simulated rats (PFC inactivation x context) first learned the list of memories employed in Experiment 1A (namely, List 1) and showed no difference in retrieval performance following acquisition to criterion \[*F*<sub>(3, 36)</sub> = 1.17, *p* = 0.33\]. The performance data of the simulated rats from the first three training blocks for List 2 was analyzed using a two-way ANOVA with inactivation and context conditions as the between subject factors and training block as the within subject factor. Similar to the data, this analysis revealed a significant main effect of inactivation condition \[*F*<sub>(1, 110)</sub> = 303.76, *p* = 0\] and a significant interaction between inactivation and context conditions \[*F*<sub>(1, 110)</sub> = 22.29, *p* = 0\]; see Figures. Simulated control rats exhibited a significant main effect of context condition \[*F*<sub>(1, 54)</sub> = 32.28, *p* = 0\], while simulated muscimol rats did not differentiate between the same and different context conditions \[*F*<sub>(1, 54)</sub> = 0.62, *p* = 0.44\] with respect to encoding the new memories from List 2, which interfered with older memories from List 1. Further, the interference from List 1 when learning List 2 memories was higher for simulated muscimol rats than simulated control rats \[*t*<sub>(18)</sub> = 5.99, *p* = 0; Figure \], as in the data shown in Figure. This was quantified using an interference index metric, which is defined as the difference between the average percent correct for List 2 vs. that for List 1 in their first five training blocks (Peters et al., 2013).

Figure 8

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0008.webp)

The errors that occur during the learning of the conflicting List 2 memories are of two types: perseverative and non-perseverative. Consider an odor that was employed in both Lists 1 and 2 and was rewarded in List 1, but not in List 2 by design. If the rat makes an error by choosing it during List 2 acquisition, it would be a perseverative error (i.e., choosing the same odor despite the change from List 1 to List 2). Along the same lines, a non-perseverative error is one in which a new odor in a List 2 problem is chosen when it is paired with an unrewarded odor from List 1. The number of errors made by the simulated rats during the five training blocks of List 2 was analyzed by a two-way repeated measures ANOVA with inactivation condition and error type as factors. As in the data, there were more perseverative errors than non-perseverative errors \[significant main effect of error type, *F*<sub>(1, 36)</sub> = 7.79, *p* = 0.0084\], and while the simulated muscimol rats made more errors than the simulated control rats \[significant main effect of inactivation condition, *F*<sub>(1, 36)</sub> = 9.73, *p* = 0.0036\], the proportion of perseverative and non-perseverative errors was not significantly different between the simulated control and muscimol rats \[no interaction between error type and inactivation condition, *F* = 0.16, *p* = 0.70; two-way ANOVA\]; see Figures.

When learning a List 2 problem in the same context, interference occurs because of the activation of conflicting memory traces (related to the corresponding List 1 problem) in each of the hippocampal subfields in general (and CA3 in particular). The projections from each CA3 engram corresponding to a List 1 associative memory to CA1, as well as auto-associative projections within CA3, need to overcome their prior tuning before new connections can be established to be able to correctly retrieve the List 2 memory. This impairment, which slows encoding, does not occur if List 2 memories are acquired in a new context; note that the “Saline Different” condition is uniformly better than “Saline Same” in Figure, as the data shown in Figure. When PFC is inactivated, there is even greater interference because the lack of top-down bias over DG allows innumerable traces within various contextual ensembles of DG cells that respond partially to the current association to be activated (see Figure [^8]). This includes the memory traces corresponding to List 1. Acquisition of List 2 memories was thus drastically affected by PFC inactivation, and also did not benefit from employing a different context. In the model, both perseverative and non-perseverative errors during List 2 learning occur because of interference from prior associations, or lack thereof, to the component of the memory engram signifying the rewarded odor. So, the relative proportion of perseverative and non-preservative errors did not significantly differ between the simulated control and muscimol rats.

### 4.4. Long-term effects of PFC inactivation

Figure [^11] provides the results of our model simulation of Experiment 3 of Peters et al. (2013), showing rats that learned the first set of odor memory associations with a deactivated PFC were surprisingly better at acquiring the second set of interfering memories in the same context under normal PFC operation. Similar to Experiment 1A, the performance data of the simulated rats from the first three training blocks of List 1 was analyzed using a two-way repeated measures ANOVA with inactivation condition and training block as factors. As in the data, simulated muscimol rats were initially less accurate in learning List 1 memories compared to simulated control rats \[significant main effect of inactivation condition, *F*<sub>(1, 54)</sub> = 186.28, *p* = 0\]. Also, there was a significant main effect of training block \[*F*<sub>(2, 54)</sub> = 105.97, *p* = 0\], but no interaction between inactivation condition and training block \[*F*<sub>(2, 54)</sub> = 0.1, *p* = 0.91\]. Though the simulated muscimol rats were initially impaired, the performance was not different between the saline and muscimol conditions by the fifth training block \[*t*<sub>(18)</sub> = −1.41, *p* = 0.17\]. Next, the performance data of the simulated rats from the five training blocks of List 2 was analyzed using a two-way repeated measures ANOVA with inactivation condition and training block as factors. Note that muscimol rats had their PFC inactivated only during the learning of List 1 for the first three blocks, and not during the learning of List 2. As in the data, simulated muscimol rats were surprisingly more accurate in learning List 2 memories compared to simulated control rats \[significant main effect of inactivation condition, *F*<sub>(1, 54)</sub> = 21.18, *p* = 0\]. Also, there was a significant main effect of training block \[*F*<sub>(2, 54)</sub> = 61.74 *p* = 0\], but no interaction between inactivation condition and training block \[*F*<sub>(2, 54)</sub> = 0.09, *p* = 0.92\]. In our model, List 1 memories for muscimol rats were initially acquired with activities enabled for all contextual ensembles in DG. As a result, CA3 memory engrams gradually became tuned to DG cells across various contextual ensembles during initial encoding. Although simulated muscimol rats did continue learning for two additional blocks with the top-down contextual bias over DG in place (i.e., with only one appropriate ensemble of DG cells facilitated), we suggest that the distributed projections from across various contextual DG ensembles to CA3 for the List 1 memory engrams were still sufficiently preserved by the time List 2 learning began. During List 2 acquisition in the same context, the activation of the conflicting memory traces in CA3 for simulated muscimol rats was not as strong as that for simulated control rats because the DG support for pattern completion in CA3 was critically shrunk to just one contextual ensemble. In other words, List 2 acquisition underwent relatively weaker interference from previously acquired List 1 memory traces for simulated muscimol rats, explaining the reversal in the encoding dynamics for List 2 between the muscimol and control rats.

Figure 9

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0009.webp)

## 5\. Discussion

The main contribution of this article is its computational and algorithmic explanation for how the hippocampus could employ top-down contextual signals originating in prefrontal cortex (PFC) to reduce interference when encoding and retrieving conflicting associative memories experienced in different contexts. Specifically, we demonstrated that external signals that modulate cell excitability to select a contextually relevant subset of dentate gyrus (DG) neurons play a key role in replicating the rat data on various negative as well as positive effects of inactivating PFC on associative memory formation and recall (Navawongse and Eichenbaum, 2013; Peters et al., 2013). Pre-training the model to learn conflicting memory associations in contexts other than those used in the experiments is the other key element we found necessary to account for the multifarious aspects of the behavioral data. This pre-training qualitatively simulates prior experiences of the adult lab rats, which can conflict with target memories when the contextual bias is suppressed as a result of PFC inactivation. In this regard, even though Experiment 1 of Peters et al. (2013) did not directly manipulate context (see Figures [^7], [^9]), we show that inactivating PFC can lead to additional corollary activation of interfering memory traces from multiple other, previously experienced contexts. Along these lines, Experiment 2 of Peters et al. (2013) and our model simulations (see Figure [^10]) show that under PFC inactivation, the advantage of a new context in reducing interference while learning a conflicting set of memory associations is lost.

As mentioned in the Introduction section, we define “context” as the functional background with respect to which salient objects in the foreground (comprising an episode) are experienced. Context is not simply a collection of spatial locations that encompass an environment; it is a more holistic construct based on rapidly fusing several relevant spatial and non-spatial cues. Its chief function is to aid in disambiguating the perception of stimuli, recall of memories, and choice of actions (Doboli et al., 2000; Lee and Lee, 2013). Several studies have implicated PFC in rapid extraction of contextual information, which is then leveraged for top-down contextual facilitation of memory-related functions ranging from recognition to recall (Bar, 2004). Moreover, different sub-regions of PFC have been shown to be involved in different aspects of cue-based episodic memory retrieval (Dobbins et al., 2002). This emerging understanding is in concert with the notion that PFC is the source of the external contextual bias to the hippocampus.

Alternative theories posit that contextual information arrives at the hippocampus through the entorhinal cortex (EC) as an explicit input that is associated with other cortical signals coding for salient objects to form an episodic memory (O'Reilly and Rudy, 2001; O'Reilly, 2004). These Complementary Learning Systems models (O'Reilly et al., 2014) perform pattern completion for the AB-AC associative learning task (Barnes and Underwood, 1959) using EC as the gateway for cortical inputs representing list elements and context, and result in the encoding of context and list items as a joint representation within DG. Although the CLS models could, in theory, simulate context-dependent memory retrieval by providing context as one of the recall cues, they would not exhibit contextual clustering of cells within the DG. Very similar list items in different contexts would result in significantly overlapping DG ensembles across contexts, which would be inconsistent with well-known data. In particular, the degree of overlap among sets of DG cells that get activated for various memories within two different contexts is about just 1% (Thompson and Best, 1989; Ramirez et al., 2013). Moreover, the selection of a new ensemble of DG cells can also be triggered by a change in the behavioral task within the same environment (Chawla et al., 2005; Leutgeb et al., 2007; Satvat et al., 2011; Schmidt et al., 2012; Deng et al., 2013). Recent experimental work has examined the role of a local inhibitory circuit in DG between granule cells and hilar perforant path (HIPP) cells that modulates the strength of contextual memories (Raza et al., 2017). In particular, the study found that the mechanism behind the formation of contextual granule cell ensembles in DG involves HIPP cells. To our knowledge, there has been only one computational model (Doboli et al., 2000) that simulates the recruitment and sustenance of contextual ensembles (“latent attractors”) of DG cells, while responding to time-varying inputs from EC. Indeed, as EC inputs change, different cells within the winner DG ensemble become active. In this model, contextual hilar cells within DG are pre-configured to receive excitatory projections from the corresponding granule cells, while they inhibit granule cells configured for the other contexts, and vice versa. Recruitment of an arbitrary ensemble can be achieved by an excitatory perturbation of the appropriate set of DG cells, pointing to control by an external source. This model, however, does not exploit the contextual coding in DG to understand interference-free pattern completion and memory retrieval in an adaptive hippocampus.

It is interesting to note that, in addition to its large size and highly sparse activity compared to other regions of the hippocampus, DG is one of the few brain areas where adult neurogenesis has been reported in mammalian brains including humans (Kuhn et al., 1996). Moreover, the rate at which new DG granule cells are born in adult mice has been shown to covary with the variety and richness of their experiences (Kempermann et al., 1997, 1998). We speculate that the self-regulated birth of new DG cells continuing through adulthood is what enables animals and humans alike to acquire memories in ever-new contexts through their lifespans without catastrophic forgetting of older contextual memories. The effect of neurogenesis in the hippocampus has been examined in computational models that simulate this experience-dependent recruitment of new granule cells and their extended process of maturation resulting in changes in their excitability (Aimone et al., 2009). This could facilitate the use of temporal information as another aspect of the contextual modulation in the encoding process (Rangel et al., 2014). Despite the high excitability of immature DG granule cells, they do not respond broadly to afferent activity from EC due to their much sparser connectivity than mature cells, supporting their role in providing orthogonal representations for encoding new memories that are similar to those previously experienced (Dieni et al., 2016). Another modeling study has investigated the advantageous role of a heterogeneous population of DG granule cells for encoding an increasingly large number of new inputs (Severa et al., 2017). In addition, the reduction of neurogenesis in DG has been experimentally observed when using focal cranial irradiation to eliminate the advantage of a new context for the acquisition of conflicting odor discrimination memories (Luu et al., 2012). While DG has been previously shown to be critical for both the encoding and recall of contextual memories of emotional experiences in rats (Hernández-Rabaza et al., 2008; Bernier et al., 2017), a recent optogenetic study has demonstrated that successful contextual fear conditioning relies on adult-born DG granule cells arising from neurogenesis (Huckleberry et al., 2018).

Depue (2012) reviewed prior literature to develop a conceptual model of prefrontal-hippocampal interactions in which PFC plays the key role of suppressing task-irrelevant memories. Three specific hypotheses for PFC-mediated inhibitory control of cue-triggered memory retrieval were considered (see their Figure [^1]); namely, (1) “direct inhibition” of specific memory engrams in the hippocampus (Anderson et al., 2004), (2) “reactivation inhibition” of the memory retrieval output of the hippocampus to its neocortical targets including EC (Depue et al., 2007), and (3) “competitive attentional inhibition” by shifting attention to distractor memory engrams in the hippocampus (Wimber et al., 2008). Depue (2012) concluded that prior behavioral and imaging studies related to white bear suppression, directed forgetting, think/no-think tasks provide support only for the direct inhibition and reactivation inhibition hypotheses. While Depue's model relates more to proactive memory suppression than to context-dependent memory retrieval, our hypothesis of PFC inhibitory control to suppress inappropriate contextual ensembles of DG cells is closer to the direct inhibition hypothesis. Large-scale optical imaging of single cells in each hippocampal subfield and the superficial and deep layers of both LEC and MEC will be required to clarify the precise modus operandi of PFC inhibition on memory circuits.

### 5.1. Possible indirect route for pfc bias of hippocampus

No direct mechanism for PFC control of inhibitory bias on DG cells has been identified, but there are some possibilities for an indirect connection. PFC can disynaptically modulate hippocampal cell excitability via hypothalamus and thalamus (Wyss et al., 1979). Engin et al. (2015) showed that tonic inhibition of DG granule cells by GABAergic interneurons, which regulates their excitability, is indeed critical for minimizing interference in the encoding of similar or overlapping memories experienced at different times. Such inhibitory control signals can originate from PFC and arrive at DG by means of hypothalamic supramammillary nucleus (SuMN) (Vertes and McKenna, 2000; Nakanishi et al., 2001). SuMN is connected strongly to DG as well as to several structures that project to the hippocampus, and has been suggested to gate the flow of neural signals within the hippocampus (Vertes, 1992) possibly by modulating cell excitability (Mizumori et al., 1989; Jiang and Khanna, 2006). SuMN has also been shown to key for achieving memory specificity (Xu and Südhof, 2013). Fear conditioning in the absence of SuMN signals to DG would lead to encoding of fear memories across various DG contextual ensembles, resulting in over-generalization to other contexts. While the PFC-SuMN-DG circuit seems pertinent as a mechanism for inhibitory bias on DG, it is unclear how the relatively small number of neurons in the SuMN are capable of biasing the huge number of very specific contextual ensembles that may be activated in the DG.

### 5.2. Testable hypotheses

Future experiments are in order to clarify the precise influences of contextual signals on hippocampal processing in general and DG in particular. In this regard, our mechanistic explanation makes several clear predictions. First, in order to match the data from Experiments 1A, 1B, and 2 of Peters et al. (2013), it was crucial that we pre-train the hippocampus with interfering memories in contexts different than those used to train the target memories in the experiments. This would suggest that PFC inactivation should not affect hippocampal function as assessed in these experiments for animals raised in a single environment, compared to animals with a large number of experiences across multiple environments. In other words, inexperienced animals do not have a storehouse of contradictory associations across different contexts that are unleashed when PFC is inactivated. On the other hand, we predict that the facilitation of List 2 acquisition due to prior PFC inactivation during learning of conflicting List 1 memories, seen in Experiment 3 of Peters et al. (2013), would still hold for these inexperienced rats. This is because the interference from List 1 on the acquisition of List 2 memories would be instantiated within the time course of the experiment. Figures [^12], [^13] (top row) show quantitative predictions of our model in the absence of pre-training for Experiments 1A and 3 of Peters et al. (2013). As can be seen in Figure [^12] with respect to Experiment 1A of Peters et al. (2013), the difference in memory behavior between the saline and muscimol conditions is eliminated during concurrent acquisition \[no effect of inactivation condition, *F*<sub>(1, 54)</sub> = 0.15, *p* = 0.70\] and greatly reduced during concurrent performance (from 30.45% drop in Figure to 3.36% drop in Figure ). In particular, there was no effect of inactivation condition during concurrent acquisition \[*F*<sub>(1, 54)</sub> = 0.15, *p* = 0.70\]. However, as can be seen in Figure [^13] (top row) with respect to Experiment 3 of Peters et al. (2013), while the difference in memory behavior between the saline and muscimol conditions is eliminated during List 1 acquisition \[no effect of inactivation condition, *F*<sub>(1, 54)</sub> = 2.52, *p* = 0.12\], the facilitation in List 2 acquisition for muscimol rats remains \[significant main effect of inactivation condition, *F*<sub>(1, 54)</sub> = 28.39, *p* = 0\]. Furthermore, it seems that the lack of previous conflicting experiences also renders the task of acquiring a list of 8 discrimination memories (namely, List 1) from scratch much easier due to the absence of any implicit interference within the hippocampal network (especially CA3).

Figure 10

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0010.webp)

Figure 11

![](https://www.frontiersin.org/api/ipx/w=1020&f=webp&v=5/https://www.frontiersin.org/files/Articles/399371/xml-images/fnhum-12-00442-g0011.webp)

We also explored the effects of varying the sparseness of activity in DG on the acquisition dynamics of conflicting List 1 and List 2 memories for Experiment 3 of Peters et al. (2013). These simulations were done in the absence of pre-training any conflicting memories to better isolate the role of sparse activities in DG for this data (see Figure [^13]). As DG activities become more dense, the pattern separability within DG for similar memories would be expected to be weakened leading to slower memory formation. However, we see no apparent differences in List 1 acquisition across the three sparseness levels (compare List 1 results from the 3 rows in Figure [^13]). While the memory capacity of our hippocampal network is reduced with more dense DG activities, it is likely much higher than the 8 discrimination memories that are being acquired in the case of no pre-training. Interestingly, the facilitation in List 2 acquisition for muscimol rats seems to exhibit a gradual decrease as sparseness levels in DG are reduced \[*k* = 10%: significant main effect of inactivation condition, *F*<sub>(1, 54)</sub> = 17.89, *p* = 0.0001; *k* = 25%: significant main effect of inactivation condition, *F*<sub>(1, 54)</sub> = 6.11, *p* = 0.0166\]. For the muscimol condition, as the activities in DG become more dense across all contextual ensembles (with increasing *k*), the proportional drop in the absolute number of active DG cells from List 1 acquisition to List 2 acquisition would likely not preclude the pattern completion of List 1 memory traces in the recurrent CA3 network (and thereby in CA1 and ECout) to interfere with the formation of List 2 memories.

Second, the number of active DG cells should increase when PFC is inactivated, because numerous contextual ensembles are enabled due to the lack of top-down inhibition, or cell excitability modulation, from PFC. This can be verified using existing optical sensing technologies to measure c-Fos (or some other immediate-early gene) expression per unit area in DG (Liu et al., 2012; Ramirez et al., 2013). Third, if the mossy fibers from DG to CA3 are lesioned, then all the contextual effects simulated here from the Navawongse and Eichenbaum (2013) and Peters et al. (2013) studies should be eliminated or greatly reduced. In particular, these animals will exhibit significant impairments in behavioral tasks that require distinguishing similar or overlapping memories acquired in different contexts.

## 6\. Conclusion

The new understanding of how PFC exerts top-down control of hippocampal memory circuits can be leveraged to causally enhance memory performance. Prior rat data suggests increased top-down attention to the context in which events occur improves the long-term stability of memories (Kentros et al., 2004; Muzzio et al., 2009a,b). Moreover, a number of human studies demonstrating declarative memory enhancement by transcranial current stimulation (tCS) during encoding have targeted the PFC (Javadi and Walsh, 2012; Javadi and Cheng, 2013). Interestingly, transfer learning, where a schema learned in one context is applied to a different context, has been shown to be inversely related to functional connectivity between PFC and hippocampus (van Kesteren et al., 2012; Gerraty et al., 2014). When contextual biasing signals from PFC on DG are weak, memories learned in one context generalize to other contexts. Stronger contextual signals from PFC lead to greater memory specificity during encoding, resulting in more stable memories. In summary, our memory model provides a computational account for the top-down contextual modulation of encoding and recall processes in the hippocampus by postulating contextual recruitment of independent pools of DG cells that critically depends on normal PFC operation.

## Statements

### Author contributions

PP conceived the study. MH and PP performed the simulation experiments. MH, PP, and RB analyzed the data. PP and MH wrote the paper.

### Funding

This material is based upon work supported by the Intelligence Advanced Research Projects Agency (IARPA) via Department of the Interior (DOI) Contract No. D10PC20021, and by the Defense Advanced Research Projects Agency (DARPA) via SPAWAR Systems Center Pacific (SSC Pacific) Contract No. N66001-14-C-4066 (Restoring Active Memory: RAM) and via Air Force Research Laboratory (AFRL) Contract No. FA8750-18-C-0103 (Lifelong Learning Machines: L2M). Any opinions, findings and conclusions or recommendations expressed in this material are those of the author(s) and do not necessarily reflect the views of IARPA, DOI, DARPA, SSC Pacific, AFRL, or the US Government.

### Conflict of interest

The authors were employed by HRL Laboratories, LLC, and have a pending patent application on a contextually biased memory system. The authors declare that the research was conducted in the absence of any commercial or financial relationships that could be construed as a potential conflict of interest.

## References

- 1

	AimoneJ. B.WilesJ.GageF. H. (2009). Computational influence of adult neurogenesis on memory encoding. *Neuron* 61, 187–202. 10.1016/j.neuron.2008.11.026
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/19186162)
	- [CrossRef](https://doi.org/10.1016/j.neuron.2008.11.026)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=J.%2BB..%2BAimone&author=J..%2BWiles&author=F.%2BH..%2BGage&publication_year=2009&title=Computational%2Binfluence%2Bof%2Badult%2Bneurogenesis%2Bon%2Bmemory%2Bencoding&journal=Neuron&volume=61&pages=187-202)
	- [View reference in article](#B1a)
- 2

	AisaB.MingusB.O'ReillyR. (2008). The emergent neural modeling system. *Neural Netw.*21, 1146–1152. 10.1016/j.neunet.2008.06.016
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/18684591)
	- [CrossRef](https://doi.org/10.1016/j.neunet.2008.06.016)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=B..%2BAisa&author=B..%2BMingus&author=R..%2BO%27Reilly&publication_year=2008&title=The%2Bemergent%2Bneural%2Bmodeling%2Bsystem&journal=Neural+Netw.&volume=21&pages=1146-1152)
	- [View reference in article](#B2a)
- 3

	AmaralD.WitterM. (1995). Hippocampal formation: the rat nervous system. *Neural Netw.*21, 1146–1152.
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=D..%2BAmaral&author=M..%2BWitter&publication_year=1995&title=Hippocampal%2Bformation%3A%2Bthe%2Brat%2Bnervous%2Bsystem&journal=Neural+Netw.&volume=21&pages=1146-1152)
	- [View reference in article](#B3a)
- 4

	AmaralD. G.WitterM. P. (1989). The three-dimensional organization of the hippocampal formation: a review of anatomical data. *Neuroscience* 31, 571–591. 10.1016/0306-4522(89)90424-7
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/2687721)
	- [CrossRef](https://doi.org/10.1016/0306-4522\(89\)90424-7)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=D.%2BG..%2BAmaral&author=M.%2BP..%2BWitter&publication_year=1989&title=The%2Bthree-dimensional%2Borganization%2Bof%2Bthe%2Bhippocampal%2Bformation%3A%2Ba%2Breview%2Bof%2Banatomical%2Bdata&journal=Neuroscience&volume=31&pages=571-591)
	- [View reference in article](#B4a)
- 5

	AndersonM. C.OchsnerK. N.KuhlB.CooperJ.RobertsonE.GabrieliS. W.et al. (2004). Neural systems underlying the suppression of unwanted memories. *Science* 303, 232–235. 10.1126/science.1089504
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/14716015)
	- [CrossRef](https://doi.org/10.1126/science.1089504)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=M.%2BC..%2BAnderson&author=K.%2BN..%2BOchsner&author=B..%2BKuhl&author=J..%2BCooper&author=E..%2BRobertson&author=S.%2BW..%2BGabrieli&publication_year=2004&title=Neural%2Bsystems%2Bunderlying%2Bthe%2Bsuppression%2Bof%2Bunwanted%2Bmemories&journal=Science&volume=303&pages=232-235)
	- [View reference in article](#B5a)
- 6

	BarM. (2004). Visual objects in context. *Nat. Rev. Neurosci.*5:617. 10.1038/nrn1476
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/15263892)
	- [CrossRef](https://doi.org/10.1038/nrn1476)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=M..%2BBar&publication_year=2004&title=Visual%2Bobjects%2Bin%2Bcontext&journal=Nat.+Rev.+Neurosci.&volume=5)
	- [View reference in article](#B6a)
- 7

	BarnesJ. M.UnderwoodB. J. (1959). “Fate” of first-list associations in transfer theory. *J. Exp. Psychol.*58:97. 10.1037/h0047507
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/13796886)
	- [CrossRef](https://doi.org/10.1037/h0047507)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=J.%2BM..%2BBarnes&author=B.%2BJ..%2BUnderwood&publication_year=1959&title=%E2%80%9CFate%E2%80%9D%2Bof%2Bfirst-list%2Bassociations%2Bin%2Btransfer%2Btheory&journal=J.+Exp.+Psychol.&volume=58)
	- [View reference in article](#B7a)
- 8

	BernierB. E.LacagninaA. F.AyoubA.ShueF.ZemelmanB. V.KrasneF. B.et al. (2017). Dentate gyrus contributes to retrieval as well as encoding: evidence from context fear conditioning, recall, and extinction. *J. Neurosci.*37, 6359–6371. 10.1523/JNEUROSCI.3029-16.2017
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/28546308)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.3029-16.2017)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=B.%2BE..%2BBernier&author=A.%2BF..%2BLacagnina&author=A..%2BAyoub&author=F..%2BShue&author=B.%2BV..%2BZemelman&author=F.%2BB..%2BKrasne&publication_year=2017&title=Dentate%2Bgyrus%2Bcontributes%2Bto%2Bretrieval%2Bas%2Bwell%2Bas%2Bencoding%3A%2Bevidence%2Bfrom%2Bcontext%2Bfear%2Bconditioning%2C%2Brecall%2C%2Band%2Bextinction&journal=J.+Neurosci.&volume=37&pages=6359-6371)
	- [View reference in article](#B8a)
- 9

	BrincatS. L.MillerE. K. (2015). Frequency-specific hippocampal-prefrontal interactions during associative learning. *Nat. Neurosci.*18:576. 10.1038/nn.3954
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/25706471)
	- [CrossRef](https://doi.org/10.1038/nn.3954)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=S.%2BL..%2BBrincat&author=E.%2BK..%2BMiller&publication_year=2015&title=Frequency-specific%2Bhippocampal-prefrontal%2Binteractions%2Bduring%2Bassociative%2Blearning&journal=Nat.+Neurosci.&volume=18)
	- [View reference in article](#B9a)
- 10

	BrunV. H.OtnassM. K.MoldenS.SteffenachH. A.WitterM. P.MoserM. B.et al. (2002). Place cells and place recognition maintained by direct entorhinal-hippocampal circuitry. *Science* 296, 2243–2246. 10.1126/science.1071089
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/12077421)
	- [CrossRef](https://doi.org/10.1126/science.1071089)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=V.%2BH..%2BBrun&author=M.%2BK..%2BOtnass&author=S..%2BMolden&author=H.%2BA..%2BSteffenach&author=M.%2BP..%2BWitter&author=M.%2BB..%2BMoser&publication_year=2002&title=Place%2Bcells%2Band%2Bplace%2Brecognition%2Bmaintained%2Bby%2Bdirect%2Bentorhinal-hippocampal%2Bcircuitry&journal=Science&volume=296&pages=2243-2246)
	- [View reference in article](#B10a)
- 11

	ChawlaM. K.GuzowskiJ. F.Ramirez-AmayaV.LipaP.HoffmanK. L.MarriottL. K.et al. (2005). Sparse, environmentally selective expression of Arc RNA in the upper blade of the rodent fascia dentata by brief spatial experience. *Hippocampus* 15, 579–586. 10.1002/hipo.20091
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/15920719)
	- [CrossRef](https://doi.org/10.1002/hipo.20091)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=M.%2BK..%2BChawla&author=J.%2BF..%2BGuzowski&author=V..%2BRamirez-Amaya&author=P..%2BLipa&author=K.%2BL..%2BHoffman&author=L.%2BK..%2BMarriott&publication_year=2005&title=Sparse%2C%2Benvironmentally%2Bselective%2Bexpression%2Bof%2BArc%2BRNA%2Bin%2Bthe%2Bupper%2Bblade%2Bof%2Bthe%2Brodent%2Bfascia%2Bdentata%2Bby%2Bbrief%2Bspatial%2Bexperience&journal=Hippocampus&volume=15&pages=579-586)
	- [View reference in article](#B11a)
- 12

	DengW.MayfordM.GageF. H. (2013). Selection of distinct populations of dentate granule cells in response to inputs as a mechanism for pattern separation in mice. *eLife* 2:e00312. 10.7554/eLife.00312
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/23538967)
	- [CrossRef](https://doi.org/10.7554/eLife.00312)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=W..%2BDeng&author=M..%2BMayford&author=F.%2BH..%2BGage&publication_year=2013&title=Selection%2Bof%2Bdistinct%2Bpopulations%2Bof%2Bdentate%2Bgranule%2Bcells%2Bin%2Bresponse%2Bto%2Binputs%2Bas%2Ba%2Bmechanism%2Bfor%2Bpattern%2Bseparation%2Bin%2Bmice&journal=eLife&volume=2)
	- [View reference in article](#B12a)
- 13

	DepueB. E. (2012). A neuroanatomical model of prefrontal inhibitory modulation of memory retrieval. *Neurosci. Biobehav. Rev.*36, 1382–1399. 10.1016/j.neubiorev.2012.02.012
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/22374224)
	- [CrossRef](https://doi.org/10.1016/j.neubiorev.2012.02.012)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=B.%2BE..%2BDepue&publication_year=2012&title=A%2Bneuroanatomical%2Bmodel%2Bof%2Bprefrontal%2Binhibitory%2Bmodulation%2Bof%2Bmemory%2Bretrieval&journal=Neurosci.+Biobehav.+Rev.&volume=36&pages=1382-1399)
	- [View reference in article](#B13a)
- 14

	DepueB. E.CurranT.BanichM. T. (2007). Prefrontal regions orchestrate suppression of emotional memories via a two-phase process. *Science* 317, 215–219. 10.1126/science.1139560
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/17626877)
	- [CrossRef](https://doi.org/10.1126/science.1139560)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=B.%2BE..%2BDepue&author=T..%2BCurran&author=M.%2BT..%2BBanich&publication_year=2007&title=Prefrontal%2Bregions%2Borchestrate%2Bsuppression%2Bof%2Bemotional%2Bmemories%2Bvia%2Ba%2Btwo-phase%2Bprocess&journal=Science&volume=317&pages=215-219)
	- [View reference in article](#B14a)
- 15

	DieniC. V.PanichiR.AimoneJ. B.KuoC. T.WadicheJ. I.Overstreet-WadicheL. (2016). Low excitatory innervation balances high intrinsic excitability of immature dentate neurons. *Nat. Commun.*7:11313. 10.1038/ncomms11313
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/27095423)
	- [CrossRef](https://doi.org/10.1038/ncomms11313)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=C.%2BV..%2BDieni&author=R..%2BPanichi&author=J.%2BB..%2BAimone&author=C.%2BT..%2BKuo&author=J.%2BI..%2BWadiche&author=L..%2BOverstreet-Wadiche&publication_year=2016&title=Low%2Bexcitatory%2Binnervation%2Bbalances%2Bhigh%2Bintrinsic%2Bexcitability%2Bof%2Bimmature%2Bdentate%2Bneurons&journal=Nat.+Commun.&volume=7)
	- [View reference in article](#B15a)
- 16

	DobbinsI. G.FoleyH.SchacterD. L.WagnerA. D. (2002). Executive control during episodic retrieval: multiple prefrontal processes subserve source memory. *Neuron* 35, 989–996. 10.1016/S0896-6273(02)00858-9
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/12372291)
	- [CrossRef](https://doi.org/10.1016/S0896-6273\(02\)00858-9)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=I.%2BG..%2BDobbins&author=H..%2BFoley&author=D.%2BL..%2BSchacter&author=A.%2BD..%2BWagner&publication_year=2002&title=Executive%2Bcontrol%2Bduring%2Bepisodic%2Bretrieval%3A%2Bmultiple%2Bprefrontal%2Bprocesses%2Bsubserve%2Bsource%2Bmemory&journal=Neuron&volume=35&pages=989-996)
	- [View reference in article](#B16a)
- 17

	DoboliS.MinaiA. A.BestP. J. (2000). Latent attractors: a model for context-dependent place representations in the hippocampus. *Neural Comput.*12, 1009–1043. 10.1162/089976600300015484
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/10905806)
	- [CrossRef](https://doi.org/10.1162/089976600300015484)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=S..%2BDoboli&author=A.%2BA..%2BMinai&author=P.%2BJ..%2BBest&publication_year=2000&title=Latent%2Battractors%3A%2Ba%2Bmodel%2Bfor%2Bcontext-dependent%2Bplace%2Brepresentations%2Bin%2Bthe%2Bhippocampus&journal=Neural+Comput.&volume=12&pages=1009-1043)
	- [View reference in article](#B17a)
- 18

	DouchampsV.JeewajeeA.BlundellP.BurgessN.LeverC. (2013). Evidence for encoding versus retrieval scheduling in the hippocampus by theta phase and acetylcholine. *J. Neurosci.*33, 8689–8704. 10.1523/JNEUROSCI.4483-12.2013
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/23678113)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.4483-12.2013)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=V..%2BDouchamps&author=A..%2BJeewajee&author=P..%2BBlundell&author=N..%2BBurgess&author=C..%2BLever&publication_year=2013&title=Evidence%2Bfor%2Bencoding%2Bversus%2Bretrieval%2Bscheduling%2Bin%2Bthe%2Bhippocampus%2Bby%2Btheta%2Bphase%2Band%2Bacetylcholine&journal=J.+Neurosci.&volume=33&pages=8689-8704)
	- [View reference in article](#B18a)
- 19

	EnginE.ZarnowskaE. D.BenkeD.TsvetkovE.SigalM.KeistR.et al. (2015). Tonic inhibitory control of dentate gyrus granule cells by α5-containing GABAA receptors reduces memory interference. *J. Neurosci.*35, 13698–13712. 10.1523/JNEUROSCI.1370-15.2015y
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/26446222)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.1370-15.2015y)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=E..%2BEngin&author=E.%2BD..%2BZarnowska&author=D..%2BBenke&author=E..%2BTsvetkov&author=M..%2BSigal&author=R..%2BKeist&publication_year=2015&title=Tonic%2Binhibitory%2Bcontrol%2Bof%2Bdentate%2Bgyrus%2Bgranule%2Bcells%2Bby%2B%CE%B15-containing%2BGABAA%2Breceptors%2Breduces%2Bmemory%2Binterference&journal=J.+Neurosci.&volume=35&pages=13698-13712)
	- [View reference in article](#B19a)
- 20

	GerratyR. T.DavidowJ. Y.WimmerG. E.KahnI.ShohamyD. (2014). Transfer of learning relates to intrinsic connectivity between hippocampus, ventromedial prefrontal cortex, and large-scale networks. *J. Neurosci.*34, 11297–11303. 10.1523/JNEUROSCI.0185-14.2014
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/25143610)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.0185-14.2014)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=R.%2BT..%2BGerraty&author=J.%2BY..%2BDavidow&author=G.%2BE..%2BWimmer&author=I..%2BKahn&author=D..%2BShohamy&publication_year=2014&title=Transfer%2Bof%2Blearning%2Brelates%2Bto%2Bintrinsic%2Bconnectivity%2Bbetween%2Bhippocampus%2C%2Bventromedial%2Bprefrontal%2Bcortex%2C%2Band%2Blarge-scale%2Bnetworks&journal=J.+Neurosci.&volume=34&pages=11297-11303)
	- [View reference in article](#B20a)
- 21

	GrossbergS. (1976). Adaptive pattern classification and universal recoding: I. Parallel development and coding of neural feature detectors. *Biol. Cybern.*23, 121–134. 10.1007/BF00344744
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/974165)
	- [CrossRef](https://doi.org/10.1007/BF00344744)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=S..%2BGrossberg&publication_year=1976&title=Adaptive%2Bpattern%2Bclassification%2Band%2Buniversal%2Brecoding%3A%2BI.%2BParallel%2Bdevelopment%2Band%2Bcoding%2Bof%2Bneural%2Bfeature%2Bdetectors&journal=Biol.+Cybern.&volume=23&pages=121-134)
	- [View reference in article](#B21a)
- 22

	HassabisD.KumaranD.SummerfieldC.BotvinickM. (2017). Neuroscience-inspired artificial intelligence. *Neuron* 95, 245–258. 10.1016/j.neuron.2017.06.011
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/28728020)
	- [CrossRef](https://doi.org/10.1016/j.neuron.2017.06.011)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=D..%2BHassabis&author=D..%2BKumaran&author=C..%2BSummerfield&author=M..%2BBotvinick&publication_year=2017&title=Neuroscience-inspired%2Bartificial%2Bintelligence&journal=Neuron&volume=95&pages=245-258)
	- [View reference in article](#B22a)
- 23

	HasselmoM. E.BodelónC.WybleB. P. (2002). A proposed function for hippocampal theta rhythm: separate phases of encoding and retrieval enhance reversal of prior learning. *Neural Comput.*14, 793–817. 10.1162/089976602317318965
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/11936962)
	- [CrossRef](https://doi.org/10.1162/089976602317318965)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=M.%2BE..%2BHasselmo&author=C..%2BBodel%C3%B3n&author=B.%2BP..%2BWyble&publication_year=2002&title=A%2Bproposed%2Bfunction%2Bfor%2Bhippocampal%2Btheta%2Brhythm%3A%2Bseparate%2Bphases%2Bof%2Bencoding%2Band%2Bretrieval%2Benhance%2Breversal%2Bof%2Bprior%2Blearning&journal=Neural+Comput.&volume=14&pages=793-817)
	- [View reference in article](#B23a)
- 24

	HenzeD. A.CardJ. P.BarrionuevoG.Ben-AriY. (1997). Large amplitude miniature excitatory postsynaptic currents in hippocampal CA3 pyramidal neurons are of mossy fiber origin. *J. Neurophysiol.*77, 1075–1086. 10.1152/jn.1997.77.3.1075
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/9084583)
	- [CrossRef](https://doi.org/10.1152/jn.1997.77.3.1075)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=D.%2BA..%2BHenze&author=J.%2BP..%2BCard&author=G..%2BBarrionuevo&author=Y..%2BBen-Ari&publication_year=1997&title=Large%2Bamplitude%2Bminiature%2Bexcitatory%2Bpostsynaptic%2Bcurrents%2Bin%2Bhippocampal%2BCA3%2Bpyramidal%2Bneurons%2Bare%2Bof%2Bmossy%2Bfiber%2Borigin&journal=J.+Neurophysiol.&volume=77&pages=1075-1086)
	- [View reference in article](#B24a)
- 25

	Hernández-RabazaV.Hontecillas-PrietoL.Velázquez-SánchezC.FerragudA.Pérez-VillabaA.ArcusaA.et al. (2008). The hippocampal dentate gyrus is essential for generating contextual memories of fear and drug-induced reward. *Neurobiol. Learn. Mem.*90, 553–559. 10.1016/j.nlm.2008.06.008
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/18644245)
	- [CrossRef](https://doi.org/10.1016/j.nlm.2008.06.008)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=V..%2BHern%C3%A1ndez-Rabaza&author=L..%2BHontecillas-Prieto&author=C..%2BVel%C3%A1zquez-S%C3%A1nchez&author=A..%2BFerragud&author=A..%2BP%C3%A9rez-Villaba&author=A..%2BArcusa&publication_year=2008&title=The%2Bhippocampal%2Bdentate%2Bgyrus%2Bis%2Bessential%2Bfor%2Bgenerating%2Bcontextual%2Bmemories%2Bof%2Bfear%2Band%2Bdrug-induced%2Breward&journal=Neurobiol.+Learn.+Mem.&volume=90&pages=553-559)
	- [View reference in article](#B25a)
- 26

	HintonG. E. (1990). Connectionist learning procedures, in *Machine Learning*, Vol. III, eds KodratoffY.MichalskiR. S. (San Mateo, CA: Morgan Kaufmann Press), 555–610.
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=G.%2BE..%2BHinton&publication_year=1990&title=Connectionist%2Blearning%2Bprocedures&journal=Machine+Learning&volume=Vol.+III&pages=555-610)
	- [View reference in article](#B26a)
- 27

	HuckleberryK. A.ShueF.CopelandT.ChitwoodR. A.YinW.DrewM. R. (2018). Dorsal and ventral hippocampal adult-born neurons contribute to context fear memory. *Neuropsychopharmacology* 43, 2487–2496. 10.1038/s41386-018-0109-6
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/29941977)
	- [CrossRef](https://doi.org/10.1038/s41386-018-0109-6)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=K.%2BA..%2BHuckleberry&author=F..%2BShue&author=T..%2BCopeland&author=R.%2BA..%2BChitwood&author=W..%2BYin&author=M.%2BR..%2BDrew&publication_year=2018&title=Dorsal%2Band%2Bventral%2Bhippocampal%2Badult-born%2Bneurons%2Bcontribute%2Bto%2Bcontext%2Bfear%2Bmemory&journal=Neuropsychopharmacology&volume=43&pages=2487-2496)
	- [View reference in article](#B27a)
- 28

	JavadiA. H.ChengP. (2013). Transcranial direct current stimulation (tDCS) enhances reconsolidation of long-term memory. *Brain Stimul.*6, 668–674. 10.1016/j.brs.2012.10.007
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/23137702)
	- [CrossRef](https://doi.org/10.1016/j.brs.2012.10.007)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=A.%2BH..%2BJavadi&author=P..%2BCheng&publication_year=2013&title=Transcranial%2Bdirect%2Bcurrent%2Bstimulation%2B%28tDCS%29%2Benhances%2Breconsolidation%2Bof%2Blong-term%2Bmemory&journal=Brain+Stimul.&volume=6&pages=668-674)
	- [View reference in article](#B28a)
- 29

	JavadiA. H.WalshV. (2012). Transcranial direct current stimulation (tDCS) of the left dorsolateral prefrontal cortex modulates declarative memory. *Brain Stimul.*5, 231–241. 10.1016/j.brs.2011.06.007
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/21840287)
	- [CrossRef](https://doi.org/10.1016/j.brs.2011.06.007)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=A.%2BH..%2BJavadi&author=V..%2BWalsh&publication_year=2012&title=Transcranial%2Bdirect%2Bcurrent%2Bstimulation%2B%28tDCS%29%2Bof%2Bthe%2Bleft%2Bdorsolateral%2Bprefrontal%2Bcortex%2Bmodulates%2Bdeclarative%2Bmemory&journal=Brain+Stimul.&volume=5&pages=231-241)
	- [View reference in article](#B29a)
- 30

	JiangF.KhannaS. (2006). Microinjection of carbachol in the supramammillary region suppresses CA1 pyramidal cell synaptic excitability. *Hippocampus* 16, 891–905. 10.1002/hipo.20219
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/16967497)
	- [CrossRef](https://doi.org/10.1002/hipo.20219)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=F..%2BJiang&author=S..%2BKhanna&publication_year=2006&title=Microinjection%2Bof%2Bcarbachol%2Bin%2Bthe%2Bsupramammillary%2Bregion%2Bsuppresses%2BCA1%2Bpyramidal%2Bcell%2Bsynaptic%2Bexcitability&journal=Hippocampus&volume=16&pages=891-905)
	- [View reference in article](#B30a)
- 31

	JonesM. W.WilsonM. A. (2005). Theta rhythms coordinate hippocampal–prefrontal interactions in a spatial memory task. *PLoS Biol.*3:e402. 10.1371/journal.pbio.0030402
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/16279838)
	- [CrossRef](https://doi.org/10.1371/journal.pbio.0030402)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=M.%2BW..%2BJones&author=M.%2BA..%2BWilson&publication_year=2005&title=Theta%2Brhythms%2Bcoordinate%2Bhippocampal%E2%80%93prefrontal%2Binteractions%2Bin%2Ba%2Bspatial%2Bmemory%2Btask&journal=PLoS+Biol.&volume=3)
	- [View reference in article](#B31a)
- 32

	JungM. W.McNaughtonB. L. (1993). Spatial selectivity of unit activity in the hippocampal granular layer. *Hippocampus* 3, 165–182. 10.1002/hipo.450030209
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/8353604)
	- [CrossRef](https://doi.org/10.1002/hipo.450030209)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=M.%2BW..%2BJung&author=B.%2BL..%2BMcNaughton&publication_year=1993&title=Spatial%2Bselectivity%2Bof%2Bunit%2Bactivity%2Bin%2Bthe%2Bhippocampal%2Bgranular%2Blayer&journal=Hippocampus&volume=3&pages=165-182)
	- [View reference in article](#B32a)
- 33

	KempermannG.KuhnH. G.GageF. H. (1997). More hippocampal neurons in adult mice living in an enriched environment. *Nature* 386:493. 10.1038/386493a0
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/9087407)
	- [CrossRef](https://doi.org/10.1038/386493a0)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=G..%2BKempermann&author=H.%2BG..%2BKuhn&author=F.%2BH..%2BGage&publication_year=1997&title=More%2Bhippocampal%2Bneurons%2Bin%2Badult%2Bmice%2Bliving%2Bin%2Ban%2Benriched%2Benvironment&journal=Nature&volume=386)
	- [View reference in article](#B33a)
- 34

	KempermannG.KuhnH. G.GageF. H. (1998). Experience-induced neurogenesis in the senescent dentate gyrus. *J. Neurosci.*18, 3206–3212. 10.1523/JNEUROSCI.18-09-03206.1998
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/9547229)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.18-09-03206.1998)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=G..%2BKempermann&author=H.%2BG..%2BKuhn&author=F.%2BH..%2BGage&publication_year=1998&title=Experience-induced%2Bneurogenesis%2Bin%2Bthe%2Bsenescent%2Bdentate%2Bgyrus&journal=J.+Neurosci.&volume=18&pages=3206-3212)
	- [View reference in article](#B34a)
- 35

	KentrosC. G.AgnihotriN. T.StreaterS.HawkinsR. D.KandelE. R. (2004). Increased attention to spatial context increases both place field stability and spatial memory. *Neuron* 42, 283–295. 10.1016/S0896-6273(04)00192-8
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/15091343)
	- [CrossRef](https://doi.org/10.1016/S0896-6273\(04\)00192-8)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=C.%2BG..%2BKentros&author=N.%2BT..%2BAgnihotri&author=S..%2BStreater&author=R.%2BD..%2BHawkins&author=E.%2BR..%2BKandel&publication_year=2004&title=Increased%2Battention%2Bto%2Bspatial%2Bcontext%2Bincreases%2Bboth%2Bplace%2Bfield%2Bstability%2Band%2Bspatial%2Bmemory&journal=Neuron&volume=42&pages=283-295)
	- [View reference in article](#B35a)
- 36

	KetzN.MorkondaS. G.O'ReillyR. C. (2013). Theta coordinated error-driven learning in the hippocampus. *PLoS Computat. Biol.*9:e1003067. 10.1371/journal.pcbi.1003067
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/23762019)
	- [CrossRef](https://doi.org/10.1371/journal.pcbi.1003067)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=N..%2BKetz&author=S.%2BG..%2BMorkonda&author=R.%2BC..%2BO%27Reilly&publication_year=2013&title=Theta%2Bcoordinated%2Berror-driven%2Blearning%2Bin%2Bthe%2Bhippocampus&journal=PLoS+Computat.+Biol.&volume=9)
	- [View reference in article](#B36a)
- 37

	KimJ.DelcassoS.LeeI. (2011). Neural correlates of object-in-place learning in hippocampus and prefrontal cortex. *J. Neurosci.*31, 16991–17006. 10.1523/JNEUROSCI.2859-11.2011
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/22114269)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.2859-11.2011)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=J..%2BKim&author=S..%2BDelcasso&author=I..%2BLee&publication_year=2011&title=Neural%2Bcorrelates%2Bof%2Bobject-in-place%2Blearning%2Bin%2Bhippocampus%2Band%2Bprefrontal%2Bcortex&journal=J.+Neurosci.&volume=31&pages=16991-17006)
	- [View reference in article](#B37a)
- 38

	KubieJ. L.MullerR. U. (1991). Multiple representations in the hippocampus. *Hippocampus* 1, 240–242. 10.1002/hipo.450010305
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/1669297)
	- [CrossRef](https://doi.org/10.1002/hipo.450010305)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=J.%2BL..%2BKubie&author=R.%2BU..%2BMuller&publication_year=1991&title=Multiple%2Brepresentations%2Bin%2Bthe%2Bhippocampus&journal=Hippocampus&volume=1&pages=240-242)
	- [View reference in article](#B38a)
- 39

	KuhnH. G.Dickinson-AnsonH.GageF. H. (1996). Neurogenesis in the dentate gyrus of the adult rat: age-related decrease of neuronal progenitor proliferation. *J. Neurosci.*16, 2027–2033. 10.1523/JNEUROSCI.16-06-02027.1996
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/8604047)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.16-06-02027.1996)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=H.%2BG..%2BKuhn&author=H..%2BDickinson-Anson&author=F.%2BH..%2BGage&publication_year=1996&title=Neurogenesis%2Bin%2Bthe%2Bdentate%2Bgyrus%2Bof%2Bthe%2Badult%2Brat%3A%2Bage-related%2Bdecrease%2Bof%2Bneuronal%2Bprogenitor%2Bproliferation&journal=J.+Neurosci.&volume=16&pages=2027-2033)
	- [View reference in article](#B39a)
- 40

	KunecS.HasselmoM. E.KopellN. (2005). Encoding and retrieval in the CA3 region of the hippocampus: a model of theta-phase separation. *J. Neurophysiol.*94, 70–82. 10.1152/jn.00731.2004
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/15728768)
	- [CrossRef](https://doi.org/10.1152/jn.00731.2004)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=S..%2BKunec&author=M.%2BE..%2BHasselmo&author=N..%2BKopell&publication_year=2005&title=Encoding%2Band%2Bretrieval%2Bin%2Bthe%2BCA3%2Bregion%2Bof%2Bthe%2Bhippocampus%3A%2Ba%2Bmodel%2Bof%2Btheta-phase%2Bseparation&journal=J.+Neurophysiol.&volume=94&pages=70-82)
	- [View reference in article](#B40a)
- 41

	LeeI.LeeS. H. (2013). Putting an object in context and acting on it: neural mechanisms of goal-directed response to contextual object. *Rev. Neurosci.*24, 27–49. 10.1515/revneuro-2012-0073
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/23183742)
	- [CrossRef](https://doi.org/10.1515/revneuro-2012-0073)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=I..%2BLee&author=S.%2BH..%2BLee&publication_year=2013&title=Putting%2Ban%2Bobject%2Bin%2Bcontext%2Band%2Bacting%2Bon%2Bit%3A%2Bneural%2Bmechanisms%2Bof%2Bgoal-directed%2Bresponse%2Bto%2Bcontextual%2Bobject&journal=Rev.+Neurosci.&volume=24&pages=27-49)
	- [View reference in article](#B41a)
- 42

	LeutgebJ. K.LeutgebS.MoserM. B.MoserE. I. (2007). Pattern separation in the dentate gyrus and CA3 of the hippocampus. *Science* 315, 961–966. 10.1126/science.1135801
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/17303747)
	- [CrossRef](https://doi.org/10.1126/science.1135801)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=J.%2BK..%2BLeutgeb&author=S..%2BLeutgeb&author=M.%2BB..%2BMoser&author=E.%2BI..%2BMoser&publication_year=2007&title=Pattern%2Bseparation%2Bin%2Bthe%2Bdentate%2Bgyrus%2Band%2BCA3%2Bof%2Bthe%2Bhippocampus&journal=Science&volume=315&pages=961-966)
	- [View reference in article](#B42a)
- 43

	LeutgebS.LeutgebJ. K.BarnesC. A.MoserE. I.McNaughtonB. L.MoserM. B. (2005). Independent codes for spatial and episodic memory in hippocampal neuronal ensembles. *Science* 309, 619–623. 10.1126/science.1114037
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/16040709)
	- [CrossRef](https://doi.org/10.1126/science.1114037)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=S..%2BLeutgeb&author=J.%2BK..%2BLeutgeb&author=C.%2BA..%2BBarnes&author=E.%2BI..%2BMoser&author=B.%2BL..%2BMcNaughton&author=M.%2BB..%2BMoser&publication_year=2005&title=Independent%2Bcodes%2Bfor%2Bspatial%2Band%2Bepisodic%2Bmemory%2Bin%2Bhippocampal%2Bneuronal%2Bensembles&journal=Science&volume=309&pages=619-623)
	- [View reference in article](#B43a)
- 44

	LeutgebS.LeutgebJ. K.TrevesA.MoserM. B.MoserE. I. (2004). Distinct ensemble codes in hippocampal areas CA3 and CA1. *Science* 305, 1295–1298. 10.1126/science.1100265
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/15272123)
	- [CrossRef](https://doi.org/10.1126/science.1100265)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=S..%2BLeutgeb&author=J.%2BK..%2BLeutgeb&author=A..%2BTreves&author=M.%2BB..%2BMoser&author=E.%2BI..%2BMoser&publication_year=2004&title=Distinct%2Bensemble%2Bcodes%2Bin%2Bhippocampal%2Bareas%2BCA3%2Band%2BCA1&journal=Science&volume=305&pages=1295-1298)
	- [View reference in article](#B44a)
- 45

	LiaoQ.LeiboJ. Z.PoggioT. A. (2016). How important is weight symmetry in backpropagation? in *AAAI* (Phoenix, AZ), 1837–1844.
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=Q..%2BLiao&author=J.%2BZ..%2BLeibo&author=T.%2BA..%2BPoggio&publication_year=2016&title=How%2Bimportant%2Bis%2Bweight%2Bsymmetry%2Bin%2Bbackpropagation%3F&journal=AAAI&pages=1837-1844)
	- [View reference in article](#B45a)
- 46

	LillicrapT. P.CowndenD.TweedD. B.AkermanC. J. (2016). Random synaptic feedback weights support error backpropagation for deep learning. *Nat. Communic.*7:13276. 10.1038/ncomms13276
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/27824044)
	- [CrossRef](https://doi.org/10.1038/ncomms13276)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=T.%2BP..%2BLillicrap&author=D..%2BCownden&author=D.%2BB..%2BTweed&author=C.%2BJ..%2BAkerman&publication_year=2016&title=Random%2Bsynaptic%2Bfeedback%2Bweights%2Bsupport%2Berror%2Bbackpropagation%2Bfor%2Bdeep%2Blearning&journal=Nat.+Communic.&volume=7)
	- [View reference in article](#B46a)
- 47

	LiuX.RamirezS.PangP. T.PuryearC. B.GovindarajanA.DeisserothK.et al. (2012). Optogenetic stimulation of a hippocampal engram activates fear memory recall. *Nature* 484:381. 10.1038/nature11028
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/22441246)
	- [CrossRef](https://doi.org/10.1038/nature11028)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=X..%2BLiu&author=S..%2BRamirez&author=P.%2BT..%2BPang&author=C.%2BB..%2BPuryear&author=A..%2BGovindarajan&author=K..%2BDeisseroth&publication_year=2012&title=Optogenetic%2Bstimulation%2Bof%2Ba%2Bhippocampal%2Bengram%2Bactivates%2Bfear%2Bmemory%2Brecall&journal=Nature&volume=484)
	- [View reference in article](#B47a)
- 48

	LuuP.SillO. C.GaoL.BeckerS.WojtowiczJ. M.SmithD. M. (2012). The role of adult hippocampal neurogenesis in reducing interference. *Behav. Neurosci.*126:381. 10.1037/a0028252
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/22642883)
	- [CrossRef](https://doi.org/10.1037/a0028252)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=P..%2BLuu&author=O.%2BC..%2BSill&author=L..%2BGao&author=S..%2BBecker&author=J.%2BM..%2BWojtowicz&author=D.%2BM..%2BSmith&publication_year=2012&title=The%2Brole%2Bof%2Badult%2Bhippocampal%2Bneurogenesis%2Bin%2Breducing%2Binterference&journal=Behav.+Neurosci.&volume=126)
	- [View reference in article](#B48a)
- 49

	MarkusE. J.QinY. L.LeonardB.SkaggsW. E.McNaughtonB. L.BarnesC. A. (1995). Interactions between location and task affect the spatial and directional firing of hippocampal neurons. *J. Neurosci.*15, 7079–7094. 10.1523/JNEUROSCI.15-11-07079.1995
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/7472463)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.15-11-07079.1995)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=E.%2BJ..%2BMarkus&author=Y.%2BL..%2BQin&author=B..%2BLeonard&author=W.%2BE..%2BSkaggs&author=B.%2BL..%2BMcNaughton&author=C.%2BA..%2BBarnes&publication_year=1995&title=Interactions%2Bbetween%2Blocation%2Band%2Btask%2Baffect%2Bthe%2Bspatial%2Band%2Bdirectional%2Bfiring%2Bof%2Bhippocampal%2Bneurons&journal=J.+Neurosci.&volume=15&pages=7079-7094)
	- [View reference in article](#B49a)
- 50

	MarrD. (1971). Simple memory: a theory for archicortex. *Philos. Trans. R. Soc. Lond. B Biol. Sci.*262:23. 10.1098/rstb.1971.0078
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/4399412)
	- [CrossRef](https://doi.org/10.1098/rstb.1971.0078)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=D..%2BMarr&publication_year=1971&title=Simple%2Bmemory%3A%2Ba%2Btheory%2Bfor%2Barchicortex&journal=Philos.+Trans.+R.+Soc.+Lond.+B+Biol.+Sci.&volume=262)
	- [View reference in article](#B50a)
- 51

	McClellandJ. L.McNaughtonB. L.O'ReillyR. C. (1995). Why there are complementary learning systems in the hippocampus and neocortex: insights from the successes and failures of connectionist models of learning and memory. *Psychol. Rev.*102:419. 10.1037/0033-295X.102.3.419
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/7624455)
	- [CrossRef](https://doi.org/10.1037/0033-295X.102.3.419)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=J.%2BL..%2BMcClelland&author=B.%2BL..%2BMcNaughton&author=R.%2BC..%2BO%27Reilly&publication_year=1995&title=Why%2Bthere%2Bare%2Bcomplementary%2Blearning%2Bsystems%2Bin%2Bthe%2Bhippocampus%2Band%2Bneocortex%3A%2Binsights%2Bfrom%2Bthe%2Bsuccesses%2Band%2Bfailures%2Bof%2Bconnectionist%2Bmodels%2Bof%2Blearning%2Band%2Bmemory&journal=Psychol.+Rev.&volume=102)
	- [View reference in article](#B51a)
- 52

	McNaughtonB. L.MorrisR. G. (1987). Hippocampal synaptic enhancement and information storage within a distributed memory system. *Trends Neurosci.*10, 408–415. 10.1016/0166-2236(87)90011-7
	- [CrossRef](https://doi.org/10.1016/0166-2236\(87\)90011-7)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=B.%2BL..%2BMcNaughton&author=R.%2BG..%2BMorris&publication_year=1987&title=Hippocampal%2Bsynaptic%2Benhancement%2Band%2Binformation%2Bstorage%2Bwithin%2Ba%2Bdistributed%2Bmemory%2Bsystem&journal=Trends+Neurosci.&volume=10&pages=408-415)
	- [View reference in article](#B52a)
- 53

	MillerE. K.CohenJ. D. (2001). An integrative theory of prefrontal cortex function. *Ann. Rev. Neurosci.*24, 167–202. 10.1146/annurev.neuro.24.1.167
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/11283309)
	- [CrossRef](https://doi.org/10.1146/annurev.neuro.24.1.167)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=E.%2BK..%2BMiller&author=J.%2BD..%2BCohen&publication_year=2001&title=An%2Bintegrative%2Btheory%2Bof%2Bprefrontal%2Bcortex%2Bfunction&journal=Ann.+Rev.+Neurosci.&volume=24&pages=167-202)
	- [View reference in article](#B53a)
- 54

	MizumoriS.McnaughtonB. L.BarnesC. A. (1989). A comparison of supramammillary and medial septal influences on hippocampal field potentials and single-unit activity. *J. Neurophysiol.*61, 15–31. 10.1152/jn.1989.61.1.15
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/2493075)
	- [CrossRef](https://doi.org/10.1152/jn.1989.61.1.15)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=S..%2BMizumori&author=B.%2BL..%2BMcnaughton&author=C.%2BA..%2BBarnes&publication_year=1989&title=A%2Bcomparison%2Bof%2Bsupramammillary%2Band%2Bmedial%2Bseptal%2Binfluences%2Bon%2Bhippocampal%2Bfield%2Bpotentials%2Band%2Bsingle-unit%2Bactivity&journal=J.+Neurophysiol.&volume=61&pages=15-31)
	- [View reference in article](#B54a)
- 55

	MuzzioI. A.KentrosC.KandelE. (2009a). What is remembered? Role of attention on the encoding and retrieval of hippocampal representations. *J. Physiol.*587, 2837–2854. 10.1113/jphysiol.2009.172445
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/19525568)
	- [CrossRef](https://doi.org/10.1113/jphysiol.2009.172445)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=I.%2BA..%2BMuzzio&author=C..%2BKentros&author=E..%2BKandel&publication_year=2009a&title=What%2Bis%2Bremembered%3F%2BRole%2Bof%2Battention%2Bon%2Bthe%2Bencoding%2Band%2Bretrieval%2Bof%2Bhippocampal%2Brepresentations&journal=J.+Physiol.&volume=587&pages=2837-2854)
	- [View reference in article](#B55a)
- 56

	MuzzioI. A.LevitaL.KulkarniJ.MonacoJ.KentrosC.SteadM.et al. (2009b). Attention enhances the retrieval and stability of visuospatial and olfactory representations in the dorsal hippocampus. *PLoS Biol.*7:e1000140. 10.1371/journal.pbio.1000140
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/19564903)
	- [CrossRef](https://doi.org/10.1371/journal.pbio.1000140)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=I.%2BA..%2BMuzzio&author=L..%2BLevita&author=J..%2BKulkarni&author=J..%2BMonaco&author=C..%2BKentros&author=M..%2BStead&publication_year=2009b&title=Attention%2Benhances%2Bthe%2Bretrieval%2Band%2Bstability%2Bof%2Bvisuospatial%2Band%2Bolfactory%2Brepresentations%2Bin%2Bthe%2Bdorsal%2Bhippocampus&journal=PLoS+Biol.&volume=7)
	- [View reference in article](#B56a)
- 57

	NaberP. A.Lopes da SilvaF. H.WitterM. P. (2001). Reciprocal connections between the entorhinal cortex and hippocampal fields CA1 and the subiculum are in register with the projections from CA1 to the subiculum. *Hippocampus* 11, 99–104. 10.1002/hipo.1028
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/11345131)
	- [CrossRef](https://doi.org/10.1002/hipo.1028)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=P.%2BA..%2BNaber&author=F.%2BH..%2BLopes%2Bda%2BSilva&author=M.%2BP..%2BWitter&publication_year=2001&title=Reciprocal%2Bconnections%2Bbetween%2Bthe%2Bentorhinal%2Bcortex%2Band%2Bhippocampal%2Bfields%2BCA1%2Band%2Bthe%2Bsubiculum%2Bare%2Bin%2Bregister%2Bwith%2Bthe%2Bprojections%2Bfrom%2BCA1%2Bto%2Bthe%2Bsubiculum&journal=Hippocampus&volume=11&pages=99-104)
	- [View reference in article](#B57a)
- 58

	NakanishiK.SaitoH.AbeK. (2001). The supramammillary nucleus contributes to associative EPSP-spike potentiation in the rat dentate gyrus *in vivo*. *Euro. J. Neurosci.*13, 793–800. 10.1046/j.1460-9568.2001.01446.x
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/11207814)
	- [CrossRef](https://doi.org/10.1046/j.1460-9568.2001.01446.x)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=K..%2BNakanishi&author=H..%2BSaito&author=K..%2BAbe&publication_year=2001&title=The%2Bsupramammillary%2Bnucleus%2Bcontributes%2Bto%2Bassociative%2BEPSP-spike%2Bpotentiation%2Bin%2Bthe%2Brat%2Bdentate%2Bgyrus%2Bin%2Bvivo&journal=Euro.+J.+Neurosci.&volume=13&pages=793-800)
	- [View reference in article](#B58a)
- 59

	NakazawaK.QuirkM. C.ChitwoodR. A.WatanabeM.YeckelM. F.SunL. D.et al. (2002). Requirement for hippocampal CA3 NMDA receptors in associative memory recall. *Science* 297, 211–218. 10.1126/science.1071795
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/12040087)
	- [CrossRef](https://doi.org/10.1126/science.1071795)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=K..%2BNakazawa&author=M.%2BC..%2BQuirk&author=R.%2BA..%2BChitwood&author=M..%2BWatanabe&author=M.%2BF..%2BYeckel&author=L.%2BD..%2BSun&publication_year=2002&title=Requirement%2Bfor%2Bhippocampal%2BCA3%2BNMDA%2Breceptors%2Bin%2Bassociative%2Bmemory%2Brecall&journal=Science&volume=297&pages=211-218)
	- [View reference in article](#B59a)
- 60

	NavawongseR.EichenbaumH. (2013). Distinct pathways for rule-based retrieval and spatial mapping of memory representations in hippocampal neurons. *J. Neurosci.*33, 1002–1013. 10.1523/JNEUROSCI.3891-12.2013
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/23325238)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.3891-12.2013)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=R..%2BNavawongse&author=H..%2BEichenbaum&publication_year=2013&title=Distinct%2Bpathways%2Bfor%2Brule-based%2Bretrieval%2Band%2Bspatial%2Bmapping%2Bof%2Bmemory%2Brepresentations%2Bin%2Bhippocampal%2Bneurons&journal=J.+Neurosci.&volume=33&pages=1002-1013)
	- [View reference in article](#B60a)
- 61

	O'ReillyR. C. (2004). The division of labor between the neocortex and hippocampus, in *Connectionist Models in Cognitive Psychology*, ed HoughtonG. (New York, NY: Psychology Press), 143.
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=R.%2BC..%2BO%27Reilly&publication_year=2004&title=The%2Bdivision%2Bof%2Blabor%2Bbetween%2Bthe%2Bneocortex%2Band%2Bhippocampus&journal=Connectionist+Models+in+Cognitive+Psychology)
	- [View reference in article](#B61a)
- 62

	O'ReillyR. C.BhattacharyyaR.HowardM. D.KetzN. (2014). Complementary learning systems. *Cogn. Sci.*38, 1229–1248. 10.1111/j.1551-6709.2011.01214.x
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/22141588)
	- [CrossRef](https://doi.org/10.1111/j.1551-6709.2011.01214.x)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=R.%2BC..%2BO%27Reilly&author=R..%2BBhattacharyya&author=M.%2BD..%2BHoward&author=N..%2BKetz&publication_year=2014&title=Complementary%2Blearning%2Bsystems&journal=Cogn.+Sci.&volume=38&pages=1229-1248)
	- [View reference in article](#B62a)
- 63

	O'ReillyR. C.MunakataY. (2000). *Computational Explorations in Cognitive Neuroscience: Understanding the Mind by Simulating the Brain*. Cambridge, MA: MIT Press.
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=R.%2BC..%2BO%27Reilly&author=Y..%2BMunakata&publication_year=2000&journal=Computational+Explorations+in+Cognitive+Neuroscience%3A+Understanding+the+Mind+by+Simulating+the+Brain)
	- [View reference in article](#B63a)
- 64

	O'ReillyR. C.RudyJ. W. (2001). Conjunctive representations in learning and memory: principles of cortical and hippocampal function. *Psychol. Rev.*108, 311–345. 10.1037/0033-295X.108.2.311
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/11381832)
	- [CrossRef](https://doi.org/10.1037/0033-295X.108.2.311)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=R.%2BC..%2BO%27Reilly&author=J.%2BW..%2BRudy&publication_year=2001&title=Conjunctive%2Brepresentations%2Bin%2Blearning%2Band%2Bmemory%3A%2Bprinciples%2Bof%2Bcortical%2Band%2Bhippocampal%2Bfunction&journal=Psychol.+Rev.&volume=108&pages=311-345)
	- [View reference in article](#B64a)
- 65

	PetersG. J.DavidC. N.MarcusM. D.SmithD. M. (2013). The medial prefrontal cortex is critical for memory retrieval and resolving interference. *Learn. Mem.*20, 201–209. 10.1101/lm.029249.112
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/23512936)
	- [CrossRef](https://doi.org/10.1101/lm.029249.112)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=G.%2BJ..%2BPeters&author=C.%2BN..%2BDavid&author=M.%2BD..%2BMarcus&author=D.%2BM..%2BSmith&publication_year=2013&title=The%2Bmedial%2Bprefrontal%2Bcortex%2Bis%2Bcritical%2Bfor%2Bmemory%2Bretrieval%2Band%2Bresolving%2Binterference&journal=Learn.+Mem.&volume=20&pages=201-209)
	- [View reference in article](#B65a)
- 66

	PeyracheA.KhamassiM.BenchenaneK.WienerS. I.BattagliaF. P. (2009). Replay of rule-learning related neural patterns in the prefrontal cortex during sleep. *Nat. Neurosci.*12:919. 10.1038/nn.2337
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/19483687)
	- [CrossRef](https://doi.org/10.1038/nn.2337)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=A..%2BPeyrache&author=M..%2BKhamassi&author=K..%2BBenchenane&author=S.%2BI..%2BWiener&author=F.%2BP..%2BBattaglia&publication_year=2009&title=Replay%2Bof%2Brule-learning%2Brelated%2Bneural%2Bpatterns%2Bin%2Bthe%2Bprefrontal%2Bcortex%2Bduring%2Bsleep&journal=Nat.+Neurosci.&volume=12)
	- [View reference in article](#B66a)
- 67

	PooM.PignatelliM.RyanT. J.TonegawaS.BonhoefferT.MartinK. C.et al. (2016). What is memory? The present state of the engram. *BMC Biol.*14:40. 10.1186/s12915-016-0261-6
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/27197636)
	- [CrossRef](https://doi.org/10.1186/s12915-016-0261-6)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=M..%2BPoo&author=M..%2BPignatelli&author=T.%2BJ..%2BRyan&author=S..%2BTonegawa&author=T..%2BBonhoeffer&author=K.%2BC..%2BMartin&publication_year=2016&title=What%2Bis%2Bmemory%3F%2BThe%2Bpresent%2Bstate%2Bof%2Bthe%2Bengram&journal=BMC+Biol.&volume=14)
	- [View reference in article](#B67a)
- 68

	PrestonA. R.EichenbaumH. (2013). Interplay of hippocampus and prefrontal cortex in memory. *Curr. Biol.*23, R764–R773. 10.1016/j.cub.2013.05.041
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/24028960)
	- [CrossRef](https://doi.org/10.1016/j.cub.2013.05.041)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=A.%2BR..%2BPreston&author=H..%2BEichenbaum&publication_year=2013&title=Interplay%2Bof%2Bhippocampus%2Band%2Bprefrontal%2Bcortex%2Bin%2Bmemory&journal=Curr.+Biol.&volume=23&pages=R764-R773)
	- [View reference in article](#B68a)
- 69

	RamirezS.LiuX.LinP. A.SuhJ.PignatelliM.RedondoR. L.et al. (2013). Creating a false memory in the hippocampus. *Science* 341, 387–391. 10.1126/science.1239073
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/23888038)
	- [CrossRef](https://doi.org/10.1126/science.1239073)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=S..%2BRamirez&author=X..%2BLiu&author=P.%2BA..%2BLin&author=J..%2BSuh&author=M..%2BPignatelli&author=R.%2BL..%2BRedondo&publication_year=2013&title=Creating%2Ba%2Bfalse%2Bmemory%2Bin%2Bthe%2Bhippocampus&journal=Science&volume=341&pages=387-391)
	- [View reference in article](#B69a)
- 70

	RangelL. M.AlexanderA. S.AimoneJ. B.WilesJ.GageF. H.ChibaA. A.et al. (2014). Temporally selective contextual encoding in the dentate gyrus of the hippocampus. *Nat. Communic.*5:3181. 10.1038/ncomms4181
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/24518986)
	- [CrossRef](https://doi.org/10.1038/ncomms4181)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=L.%2BM..%2BRangel&author=A.%2BS..%2BAlexander&author=J.%2BB..%2BAimone&author=J..%2BWiles&author=F.%2BH..%2BGage&author=A.%2BA..%2BChiba&publication_year=2014&title=Temporally%2Bselective%2Bcontextual%2Bencoding%2Bin%2Bthe%2Bdentate%2Bgyrus%2Bof%2Bthe%2Bhippocampus&journal=Nat.+Communic.&volume=5)
	- [View reference in article](#B70a)
- 71

	RazaS. A.AlbrechtA.ÇalişkanG.MüllerB.DemirayY. E.LudewigS.et al. (2017). HIPP neurons in the dentate gyrus mediate the cholinergic modulation of background context memory salience. *Nat. Communic.*8:189. 10.1038/s41467-017-00205-3
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/28775269)
	- [CrossRef](https://doi.org/10.1038/s41467-017-00205-3)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=S.%2BA..%2BRaza&author=A..%2BAlbrecht&author=G..%2B%C3%87ali%C5%9Fkan&author=B..%2BM%C3%BCller&author=Y.%2BE..%2BDemiray&author=S..%2BLudewig&publication_year=2017&title=HIPP%2Bneurons%2Bin%2Bthe%2Bdentate%2Bgyrus%2Bmediate%2Bthe%2Bcholinergic%2Bmodulation%2Bof%2Bbackground%2Bcontext%2Bmemory%2Bsalience&journal=Nat.+Communic.&volume=8)
	- [View reference in article](#B71a)
- 72

	RumelhartD. E.ZipserD. (1986). Chapter 5: Feature discovery by competitive learning, in *Parallel Distributed Processing: Explorations in the Microstructure of Cognition*, Vol. 1, eds FeldmanJ. A.HayesP. J.RumelhartD. E. (Cambridge, MA: MIT Press), 151–193. USA.
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=D.%2BE..%2BRumelhart&author=D..%2BZipser&publication_year=1986&title=Chapter%2B5%3A%2BFeature%2Bdiscovery%2Bby%2Bcompetitive%2Blearning&journal=Parallel+Distributed+Processing%3A+Explorations+in+the+Microstructure+of+Cognition&volume=Vol.+1&pages=151-193)
	- [View reference in article](#B72a)
- 73

	SatvatE.SchmidtB.ArgravesM.MarroneD. F.MarkusE. J. (2011). Changes in task demands alter the pattern of zif268 expression in the dentate gyrus. *J. Neurosci.*31, 7163–7167. 10.1523/JNEUROSCI.0094-11.2011
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/21562279)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.0094-11.2011)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=E..%2BSatvat&author=B..%2BSchmidt&author=M..%2BArgraves&author=D.%2BF..%2BMarrone&author=E.%2BJ..%2BMarkus&publication_year=2011&title=Changes%2Bin%2Btask%2Bdemands%2Balter%2Bthe%2Bpattern%2Bof%2Bzif268%2Bexpression%2Bin%2Bthe%2Bdentate%2Bgyrus&journal=J.+Neurosci.&volume=31&pages=7163-7167)
	- [View reference in article](#B73a)
- 74

	ScellierB.BengioY. (2017). Equilibrium propagation: Bridging the gap between energy-based models and backpropagation. *Front. Comput. Neurosci.*11:24. 10.3389/fncom.2017.00024
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/28522969)
	- [CrossRef](https://doi.org/10.3389/fncom.2017.00024)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=B..%2BScellier&author=Y..%2BBengio&publication_year=2017&title=Equilibrium%2Bpropagation%3A%2BBridging%2Bthe%2Bgap%2Bbetween%2Benergy-based%2Bmodels%2Band%2Bbackpropagation&journal=Front.+Comput.+Neurosci.&volume=11)
	- [View reference in article](#B74a)
- 75

	SchmidtB.MarroneD. F.MarkusE. J. (2012). Disambiguating the similar: the dentate gyrus and pattern separation. *Behav. Brain Res.*226, 56–65. 10.1016/j.bbr.2011.08.039
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/21907247)
	- [CrossRef](https://doi.org/10.1016/j.bbr.2011.08.039)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=B..%2BSchmidt&author=D.%2BF..%2BMarrone&author=E.%2BJ..%2BMarkus&publication_year=2012&title=Disambiguating%2Bthe%2Bsimilar%3A%2Bthe%2Bdentate%2Bgyrus%2Band%2Bpattern%2Bseparation&journal=Behav.+Brain+Res.&volume=226&pages=56-65)
	- [View reference in article](#B75a)
- 76

	SeveraW.ParekhO.JamesC. D.AimoneJ. B. (2017). A combinatorial model for dentate gyrus sparse coding. *Neural Comput.*29, 94–117. 10.1162/NECO\_a\_00905
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/27764589)
	- [CrossRef](https://doi.org/10.1162/NECO_a_00905)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=W..%2BSevera&author=O..%2BParekh&author=C.%2BD..%2BJames&author=J.%2BB..%2BAimone&publication_year=2017&title=A%2Bcombinatorial%2Bmodel%2Bfor%2Bdentate%2Bgyrus%2Bsparse%2Bcoding&journal=Neural+Comput.&volume=29&pages=94-117)
	- [View reference in article](#B76a)
- 77

	SiapasA. G.WilsonM. A. (1998). Coordinated interactions between hippocampal ripples and cortical spindles during slow-wave sleep. *Neuron* 21, 1123–1128. 10.1016/S0896-6273(00)80629-7
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/9856467)
	- [CrossRef](https://doi.org/10.1016/S0896-6273\(00\)80629-7)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=A.%2BG..%2BSiapas&author=M.%2BA..%2BWilson&publication_year=1998&title=Coordinated%2Binteractions%2Bbetween%2Bhippocampal%2Bripples%2Band%2Bcortical%2Bspindles%2Bduring%2Bslow-wave%2Bsleep&journal=Neuron&volume=21&pages=1123-1128)
	- [View reference in article](#B77a)
- 78

	SquireL. R.AlvarezP. (1995). Retrograde amnesia and memory consolidation: a neurobiological perspective. *Curr. Opin. Neurobiol.*5, 169–177. 10.1016/0959-4388(95)80023-9
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/7620304)
	- [CrossRef](https://doi.org/10.1016/0959-4388\(95\)80023-9)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=L.%2BR..%2BSquire&author=P..%2BAlvarez&publication_year=1995&title=Retrograde%2Bamnesia%2Band%2Bmemory%2Bconsolidation%3A%2Ba%2Bneurobiological%2Bperspective&journal=Curr.+Opin.+Neurobiol.&volume=5&pages=169-177)
	- [View reference in article](#B78a)
- 79

	ThompsonL. T.BestP. J. (1989). Place cells and silent cells in the hippocampus of freely-behaving rats. *J. Neurosci.*9, 2382–2390. 10.1523/JNEUROSCI.09-07-02382.1989
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/2746333)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.09-07-02382.1989)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=L.%2BT..%2BThompson&author=P.%2BJ..%2BBest&publication_year=1989&title=Place%2Bcells%2Band%2Bsilent%2Bcells%2Bin%2Bthe%2Bhippocampus%2Bof%2Bfreely-behaving%2Brats&journal=J.+Neurosci.&volume=9&pages=2382-2390)
	- [View reference in article](#B79a)
- 80

	TrevesA.RollsE. T. (1994). Computational analysis of the role of the hippocampus in memory. *Hippocampus* 4, 374–391. 10.1002/hipo.450040319
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/7842058)
	- [CrossRef](https://doi.org/10.1002/hipo.450040319)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=A..%2BTreves&author=E.%2BT..%2BRolls&publication_year=1994&title=Computational%2Banalysis%2Bof%2Bthe%2Brole%2Bof%2Bthe%2Bhippocampus%2Bin%2Bmemory&journal=Hippocampus&volume=4&pages=374-391)
	- [View reference in article](#B80a)
- 81

	van KesterenM. T.RuiterD. J.FernándezG.HensonR. N. (2012). How schema and novelty augment memory formation. *Trends Neurosci.*35, 211–219. 10.1016/j.tins.2012.02.001
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/22398180)
	- [CrossRef](https://doi.org/10.1016/j.tins.2012.02.001)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=M.%2BT..%2Bvan%2BKesteren&author=D.%2BJ..%2BRuiter&author=G..%2BFern%C3%A1ndez&author=R.%2BN..%2BHenson&publication_year=2012&title=How%2Bschema%2Band%2Bnovelty%2Baugment%2Bmemory%2Bformation&journal=Trends+Neurosci.&volume=35&pages=211-219)
	- [View reference in article](#B81a)
- 82

	VertesR. P. (1992). PHA-L analysis of projections from the supramammillary nucleus in the rat. *J. Comparat. Neurol.*326, 595–622. 10.1002/cne.903260408
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/1484125)
	- [CrossRef](https://doi.org/10.1002/cne.903260408)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=R.%2BP..%2BVertes&publication_year=1992&title=PHA-L%2Banalysis%2Bof%2Bprojections%2Bfrom%2Bthe%2Bsupramammillary%2Bnucleus%2Bin%2Bthe%2Brat&journal=J.+Comparat.+Neurol.&volume=326&pages=595-622)
	- [View reference in article](#B82a)
- 83

	VertesR. P.McKennaJ. T. (2000). Collateral projections from the supramammillary nucleus to the medial septum and hippocampus. *Synapse* 38, 281–293. 10.1002/1098-2396(20001201)38:3<281::AID-SYN7>3.0.CO;2-6
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/11020231)
	- [CrossRef](https://doi.org/10.1002/1098-2396\(20001201\)38:3%3C281::AID-SYN7%3E3.0.CO;2-6)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=R.%2BP..%2BVertes&author=J.%2BT..%2BMcKenna&publication_year=2000&title=Collateral%2Bprojections%2Bfrom%2Bthe%2Bsupramammillary%2Bnucleus%2Bto%2Bthe%2Bmedial%2Bseptum%2Band%2Bhippocampus&journal=Synapse&volume=38&pages=281-293)
	- [View reference in article](#B83a)
- 84

	WhittingtonJ. C. R.BogaczR. (2017). An approximation of the error backpropagation algorithm in a predictive coding network with local hebbian synaptic plasticity. *Neural Comput.*29, 1229–1262. 10.1162/NECO\_a\_00949
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/28333583)
	- [CrossRef](https://doi.org/10.1162/NECO_a_00949)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=J.%2BC.%2BR..%2BWhittington&author=R..%2BBogacz&publication_year=2017&title=An%2Bapproximation%2Bof%2Bthe%2Berror%2Bbackpropagation%2Balgorithm%2Bin%2Ba%2Bpredictive%2Bcoding%2Bnetwork%2Bwith%2Blocal%2Bhebbian%2Bsynaptic%2Bplasticity&journal=Neural+Comput.&volume=29&pages=1229-1262)
	- [View reference in article](#B84a)
- 85

	WimberM.BäumlK. H.BergströmZ.MarkopoulosG.HeinzeH. J.Richardson-KlavehnA. (2008). Neural markers of inhibition in human memory retrieval. *J. Neurosci.*28, 13419–13427. 10.1523/JNEUROSCI.1916-08.2008
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/19074015)
	- [CrossRef](https://doi.org/10.1523/JNEUROSCI.1916-08.2008)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=M..%2BWimber&author=K.%2BH..%2BB%C3%A4uml&author=Z..%2BBergstr%C3%B6m&author=G..%2BMarkopoulos&author=H.%2BJ..%2BHeinze&author=A..%2BRichardson-Klavehn&publication_year=2008&title=Neural%2Bmarkers%2Bof%2Binhibition%2Bin%2Bhuman%2Bmemory%2Bretrieval&journal=J.+Neurosci.&volume=28&pages=13419-13427)
	- [View reference in article](#B85a)
- 86

	WyssJ. M.SwansonL. W.CowanW. M. (1979). A study of subcortical afferents to the hippocampal formation in the rat. *Neuroscience* 4, 463–476. 10.1016/0306-4522(79)90124-6
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/107474)
	- [CrossRef](https://doi.org/10.1016/0306-4522\(79\)90124-6)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=J.%2BM..%2BWyss&author=L.%2BW..%2BSwanson&author=W.%2BM..%2BCowan&publication_year=1979&title=A%2Bstudy%2Bof%2Bsubcortical%2Bafferents%2Bto%2Bthe%2Bhippocampal%2Bformation%2Bin%2Bthe%2Brat&journal=Neuroscience&volume=4&pages=463-476)
	- [View reference in article](#B86a)
- 87

	XuW.SüdhofT. C. (2013). A neural circuit for memory specificity and generalization. *Science* 339, 1290–1295. 10.1126/science.1229534
	- [Pubmed Abstract](https://pubmed.ncbi.nlm.nih.gov/23493706)
	- [CrossRef](https://doi.org/10.1126/science.1229534)
	- [Google Scholar](http://scholar.google.com/scholar_lookup?author=W..%2BXu&author=T.%2BC..%2BS%C3%BCdhof&publication_year=2013&title=A%2Bneural%2Bcircuit%2Bfor%2Bmemory%2Bspecificity%2Band%2Bgeneralization&journal=Science&volume=339&pages=1290-1295)
	- [View reference in article](#B87a)

## Summary

Keywords

hippocampus, contextual coding, pattern completion, dentate gyrus, memory encoding, memory retrieval, memory interference, catastrophic forgetting

Citation

Pilly PK, Howard MD and Bhattacharyya R (2018) Modeling Contextual Modulation of Memory Associations in the Hippocampus. *Front. Hum. Neurosci.* 12:442. doi: [10.3389/fnhum.2018.00442](http://dx.doi.org/10.3389/fnhum.2018.00442)

Received

22 May 2018

Accepted

12 October 2018

Published

09 November 2018

Volume

12 - 2018

Edited by

Michael A. Yassa, University of California, Irvine, United States

Reviewed by

Avi Mendelsohn, University of Haifa, Israel; James B. Aimone, Sandia National Laboratories (SNL), United States

Updates

Copyright